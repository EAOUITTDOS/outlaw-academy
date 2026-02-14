# Outlaw Academy - Graphics & Payment Updates (2026)

## ✅ Completed Changes

### 1. **Hard-Coded CashApp Buttons** ✅
- **File**: [courses/templates/courses/dashboard.html](courses/templates/courses/dashboard.html)
- **Change**: Replaced database-variable buttons with hard-coded CashApp links
- **Links**:
  - Primary: `https://cash.app/$JesseJamesUnlimited` (PAY $6.99 button)
  - Backup: `https://cash.app/$jessejamesunlimited2` (DONATE button)
- **Result**: Buttons are now clickable and open CashApp directly

---

### 2. **Upgraded to GLTFLoader for Real 3D Models** ✅
- **Files Updated**:
  - [visuals/templates/visuals/target.html](visuals/templates/visuals/target.html)
  - [visuals/templates/visuals/house.html](visuals/templates/visuals/house.html)
- **Change**: Added GLTFLoader (Three.js) to load `.GLB` and `.GLTF` 3D models
- **Directory Created**: `static/models/`
- **Fallback**: Procedural generation still works if models not found

---

## 📦 How to Add Professional 3D Models

### Step 1: Download from Sketchfab
1. Visit: **https://sketchfab.com/**
2. Search for:
   - `"cyberpunk pagoda"` → for target.html
   - `"dragon 3d model"` or `"hydra monster"` → for animations  
   - `"vault door"` or `"futuristic safe"` → for house.html
3. **Filter by**: "Downloadable" ✓
4. **Choose format**: `.GLB` or `.GLTF` (these load directly in browsers)

### Step 2: Place in Project
```
OutlawAcademy/
├── static/
│   ├── models/
│   │   ├── pagoda.glb          ← target.html loads this
│   │   ├── hydra.glb           ← attack animation model
│   │   └── vault.glb           ← house.html loads this
```

### Step 3: Done!
- The loader code is **already configured**
- Models load automatically if present
- Falls back to procedural if models missing

---

## 🎨 Current Graphics Setup

### target.html (Pagoda Fortress)
- **Loader**: GLTFLoader loads `pagoda.glb`
- **Fallback**: Procedural 6-tier pagoda with lanterns
- **Model Features**:
  - Shadow mapping enabled
  - Cinematic lighting (cyan + accent)
  - Dynamic animations on attack

### house.html (Vault House)
- **Loader**: GLTFLoader loads `vault.glb`
- **Fallback**: Procedural wireframe house with door
- **Model Features**:
  - Wire-rendered in cyan-blue
  - Glitch effects on attack
  - Color morphing (cyan → hot pink → lime)

### terminal.html (Kali Tools)
- 18+ professional penetration testing tools available
- Includes: Metasploit, Nmap, Burp Suite, Wireshark, etc.
- Admin/sudo escalation for privileged operations

---

## 🚀 Quick Model Download Guide

### Best Free Cyberpunk Pagoda Models:
- Search: `"shrine 3d model"` (filter: .glb, free, downloadable)
- Or: `"asian temple"` for more architectural options

### Best Free Dragon/Hydra Models:
- Search: `"dragon rigged"` (filter: .glb, free, downloadable)  
- Or: `"serpent creature"` for more monster options

### Export Format:
- **Always choose**: `.GLB` (best for web browsers)
- **Alternative**: `.GLTF` + textures folder
- **File size**: Aim for < 10MB for fast loading

---

## 📊 File Structure After Setup
```
OutlawAcademy/
├── courses/
│   ├── templates/
│   │   └── courses/
│   │       ├── dashboard.html      ← CashApp buttons (DONE)
│   │       └── terminal.html       ← 18 tools available
│   ├── consumers.py                ← Admin escalation support
│   └── models.py
├── visuals/
│   ├── templates/
│   │   └── visuals/
│   │       ├── house.html          ← GLTFLoader ready
│   │       └── target.html         ← GLTFLoader ready
│   └── views.py
├── static/
│   └── models/                     ← 3D models go here
│       ├── pagoda.glb              ← Download from Sketchfab
│       ├── hydra.glb               ← Download from Sketchfab
│       └── vault.glb               ← Download from Sketchfab
└── MODELS_SETUP.md                 ← Setup guide
```

---

## 🎯 Next Steps

1. **Visit Sketchfab**: https://sketchfab.com/
2. **Download 3 Models**: pagoda, dragon/hydra, vault
3. **Place Files**: Into `static/models/` directory
4. **Refresh Page**: Models load automatically!

**That's it!** Your site now has:
- ✅ Working CashApp payment buttons
- ✅ Professional 3D model support
- ✅ Fallback procedural graphics
- ✅ 18 hacking tools in terminal
- ✅ 2026-ready visual design

---

## 🔧 Troubleshooting

**Q: Models not loading?**
- A: Check browser console (F12 → Console tab)
- A: Verify files in `static/models/` directory
- A: Ensure `.glb` file is < 50MB
- A: Fallback procedural graphics will display instead

**Q: Which Sketchfab models work best?**
- A: Look for models with **low polygon count** (< 100k)
- A: Download as **single .glb file** (not .zip with textures)
- A: Preview before downloading to ensure style matches

**Q: Do I need to modify code?**
- A: **No!** Just place `.glb` files in the right folder
- A: Loader auto-detects and scales models

---

Generated: February 14, 2026
LastUpdate: Graphics & Payment System Modernization
