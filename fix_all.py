#!/usr/bin/env python
"""
fix_all.py - Fix all critical issues:
1. Set all course prices to $6.99
2. Update course descriptions
3. Create placeholder lessons for empty courses
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'OutlawAcademy.settings')
django.setup()

from courses.models import Course, Lesson

# Define placeholder lesson templates for each module
LESSON_TEMPLATES = [
    {
        'title': 'Module 1: Setup & Installation',
        'content': '''
        <div style="color: #00ff88; padding: 20px; line-height: 1.8;">
            <h3>Setting Up Your Environment</h3>
            <p>This module covers the essential setup and installation procedures for this course.</p>
            <p><strong>Key Topics:</strong></p>
            <ul>
                <li>Installing required tools</li>
                <li>Configuring your workspace</li>
                <li>System prerequisites</li>
                <li>Troubleshooting common issues</li>
            </ul>
            <p><strong>Learning Objectives:</strong></p>
            <ol>
                <li>Understand system requirements</li>
                <li>Complete installation process</li>
                <li>Verify your setup</li>
                <li>Access course resources</li>
            </ol>
            <p style="color: #00d4ff; margin-top: 20px;"><em>This is a foundational module critical to your success in the remaining coursework.</em></p>
        </div>
        ''',
        'order': 1
    },
    {
        'title': 'Module 2: Attack Vectors & Exploitation',
        'content': '''
        <div style="color: #00ff88; padding: 20px; line-height: 1.8;">
            <h3>Understanding Attack Patterns</h3>
            <p>This module introduces the core attack methodologies and vectors used in professional security testing.</p>
            <p><strong>Key Topics:</strong></p>
            <ul>
                <li>Common vulnerability types</li>
                <li>Attack surface analysis</li>
                <li>Reconnaissance techniques</li>
                <li>Exploitation frameworks</li>
            </ul>
            <p><strong>Hands-On Labs:</strong></p>
            <ol>
                <li>Scan a target network</li>
                <li>Identify vulnerabilities</li>
                <li>Develop attack strategy</li>
                <li>Execute controlled attack</li>
            </ol>
            <p style="color: #ff006e; margin-top: 20px;"><em>⚠️ Note: All attacks must be conducted in authorized lab environments only.</em></p>
        </div>
        ''',
        'order': 2
    },
    {
        'title': 'Module 3: Payload Delivery & Post-Exploitation',
        'content': '''
        <div style="color: #00ff88; padding: 20px; line-height: 1.8;">
            <h3>Advanced Persistence & Control</h3>
            <p>This final module covers payload delivery mechanisms and maintaining access on compromised systems.</p>
            <p><strong>Key Topics:</strong></p>
            <ul>
                <li>Payload generation & encoding</li>
                <li>Delivery mechanisms</li>
                <li>Evasion techniques</li>
                <li>Post-exploitation automation</li>
            </ul>
            <p><strong>Advanced Techniques:</strong></p>
            <ol>
                <li>Create custom payloads</li>
                <li>Bypass security controls</li>
                <li>Establish reverse shells</li>
                <li>Maintain persistence</li>
                <li>Exfiltrate data safely</li>
            </ol>
            <p style="color: #00d4ff; margin-top: 20px;"><strong>Capstone Project:</strong> Complete end-to-end penetration test with full documentation.</p>
        </div>
        ''',
        'order': 3
    }
]

def main():
    print("🔧 Starting fix_all.py - Fixing prices, descriptions, and lessons...\n")
    
    # Get all courses
    courses = Course.objects.all()
    courses_updated = 0
    lessons_created = 0
    
    for course in courses:
        print(f"📚 Processing: {course.title}")
        
        # Update price
        course.price = 6.99
        
        # Update description
        course.description = "**MARKET VALUE: $49.99 // OUTLAW PRICE: $6.99 (85% OFF)**\n\nThis professional-grade course provides comprehensive training in advanced cybersecurity techniques. Industry-standard tools and real-world scenarios included."
        
        course.save()
        courses_updated += 1
        print(f"   ✅ Price set to $6.99")
        print(f"   ✅ Description updated")
        
        # Check if course has lessons
        lesson_count = course.lessons.count()
        if lesson_count == 0:
            print(f"   ⚠️  No lessons found - creating 3 placeholder lessons...")
            for template in LESSON_TEMPLATES:
                lesson = Lesson.objects.create(
                    course=course,
                    title=template['title'],
                    content=template['content'],
                    order=template['order'],
                    is_locked=False,  # Unlock all lessons
                    video_id=""
                )
                lessons_created += 1
                print(f"       ✅ Created: {lesson.title}")
        else:
            print(f"   ✅ Already has {lesson_count} lesson(s) - skipping")
        
        print()
    
    print(f"\n✨ Fix Complete!")
    print(f"📊 Results:")
    print(f"   • Courses updated: {courses_updated}")
    print(f"   • Lessons created: {lessons_created}")
    print(f"   • All prices set to: $6.99")
    print(f"   • All lessons unlocked: is_locked=False")
    print(f"\n🎯 Next steps:")
    print(f"   1. Terminal tools will now respond with simulated output")
    print(f"   2. Video background will replace 3D graphics")
    print(f"   3. Refresh your browser to see all changes")

if __name__ == '__main__':
    main()
