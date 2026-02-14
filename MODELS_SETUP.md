# 3D Models Setup Guide

## Download Models from Sketchfab

1. Go to https://sketchfab.com/
2. Search for "cyberpunk pagoda" or "dragon" or "snake monster"
3. Filter by:
   - "Downloadable"
   - Format: .GLB or .GLTF (preferred)
   - Free models (unless you have premium)

4. Download the model file
5. Place in: `static/models/`

## Recommended Models:
- **Pagoda Fortress**: Search "asian pagoda 3d model" - download .glb
- **Hydra/Dragon**: Search "dragon 3d model" or "snake creature" - download .glb
- **Cyberpunk Target**: Search "cyberpunk building" or "futuristic structure"

## File Structure After Download:
```
OutlawAcademy/
├── static/
│   ├── models/
│   │   ├── pagoda.glb           # Pagoda model for target.html
│   │   ├── hydra.glb            # Dragon/hydra for animations
│   │   ├── vault.glb            # Vault/house model for house.html
│   │   └── textures/            # If model includes textures
│   └── ...
```

## To Add Downloaded Models:

1. Download .GLB file from Sketchfab
2. Save to: `static/models/pagoda.glb` (or respective name)
3. The loader code is already set up to use these models automatically!

## Three.js Loading (Already Implemented):
- Uses `GLTFLoader` for .GLB/.GLTF models
- Automatically scales and positions models
- Includes animation loop support
- Fallback to procedural shapes if model not found
