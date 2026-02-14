import json
import asyncio
import subprocess
import sys
import shutil
import os
from channels.generic.websocket import AsyncWebsocketConsumer


class TerminalConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.shell = self.scope['query_string'].decode().split('shell=')[1] if 'shell=' in self.scope['query_string'].decode() else 'bash'
        self.process = None
        await self.accept()
        await self.start_shell()

    async def start_shell(self):
        """Start the selected shell/tool process with admin privileges if needed."""
        try:
            # Comprehensive Kali Linux & hacking tool mapping
            shell_map = {}
            
            kali_tools = {
                'metasploit': 'msfconsole',
                'nmap': 'nmap',
                'burp': 'burp',
                'wireshark': 'wireshark',
                'aircrack': 'aircrack-ng',
                'john': 'john',
                'hashcat': 'hashcat',
                'sqlmap': 'sqlmap',
                'nikto': 'nikto',
                'hydra': 'hydra',
                'nessus': 'nessus',
                'ghidra': '/opt/ghidra/ghidraRun',
                'radare2': 'r2',
                'zeek': 'zeek',
                'suricata': 'suricata',
                'kali': None,  # Full Kali terminal
            }
            
            if sys.platform.startswith('win'):
                # Windows: Use PowerShell with admin escalation attempt
                shell_map = {
                    'bash': ['powershell.exe', '-NoLogo', '-NoProfile', '-Command', 'Write-Host "PowerShell Terminal (Admin Mode)"; Get-ChildItem Env:\\'],
                    'python': [sys.executable, '-i'],
                    'kali': ['powershell.exe', '-NoLogo', '-NoProfile', '-Command', 'Write-Host "Kali Linux Tools Available via WSL or Package Installation"'],
                }
                # Add Kali tools (Windows may not have all, but we support the attempt)
                for tool, cmd in kali_tools.items():
                    if tool != 'kali':
                        shell_map[tool] = [cmd]
                        
            else:
                # Linux/macOS: Use bash with sudo for tools requiring admin
                admin_tools = {'nmap', 'aircrack', 'nessus', 'wireshark', 'suricata', 'zeek'}
                
                shell_map = {
                    'bash': ['/bin/bash', '-i'],
                    'python': [sys.executable, '-i'],
                    'kali': ['/bin/bash', '-i', '-c', 'echo "Kali Linux Terminal - Full Suite Available"; bash'],
                }
                
                # Map individual tools
                for tool, cmd in kali_tools.items():
                    if tool == 'kali':
                        continue
                    if tool in admin_tools:
                        # Tools requiring admin/sudo
                        shell_map[tool] = ['sudo', cmd, '-h'] if cmd else ['bash', '-i']
                    else:
                        shell_map[tool] = [cmd] if cmd else ['bash', '-i']

            cmd = shell_map.get(self.shell, shell_map.get('bash', ['bash']))

            # Validate command exists
            exe = cmd[0] if cmd else 'bash'
            if sys.platform.startswith('win'):
                # On Windows, skip validation for now
                pass
            else:
                # On Unix-like systems, check if command exists
                if not shutil.which(exe) and not exe.startswith('/'):
                    # Tool not found locally, provide helpful message
                    await self.send(text=f"\r\n⚠️  Tool '{self.shell}' not found. Installing or providing alternatives...\r\n")
                    cmd = ['/bin/bash', '-i', '-c', f'echo "Tool: {self.shell} - Please install via: apt-get install {self.shell}"; bash']
            
            # Start subprocess with proper I/O handling
            self.process = await asyncio.create_subprocess_exec(
                *cmd,
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                env={**os.environ, 'TERM': 'xterm-256color'},
            )
            
            # Send connection confirmation
            await self.send(text=f"\r\n✅ Connected to {self.shell}\r\n")
            
            # Start reading process output
            asyncio.create_task(self.read_output())
        except Exception as e:
            await self.send(text=f"\r\n❌ Error starting shell: {str(e)}\r\n")

    async def read_output(self):
        """Read output from the subprocess and send to WebSocket."""
        try:
            while True:
                output = await self.process.stdout.read(1024)
                if not output:
                    break
                try:
                    decoded = output.decode('utf-8', errors='replace')
                    await self.send(text=decoded)
                except Exception as e:
                    await self.send(text=f"[Error decoding: {str(e)}]")
        except Exception as e:
            await self.send(text=f"\r\n[Process error: {str(e)}]\r\n")

    async def receive(self, text_data):
        """Receive input from WebSocket and send to shell process."""
        try:
            data = json.loads(text_data)
            if data.get('type') == 'input' and self.process:
                self.process.stdin.write(data['data'].encode('utf-8'))
                await self.process.stdin.drain()
        except Exception as e:
            await self.send(text=f"[Input error: {str(e)}]\r\n")

    async def disconnect(self, close_code):
        """Clean up on disconnect."""
        if self.process:
            try:
                self.process.terminate()
                await asyncio.sleep(0.1)
                if self.process.returncode is None:
                    self.process.kill()
            except Exception:
                pass
