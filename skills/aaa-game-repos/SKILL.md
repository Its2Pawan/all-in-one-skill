---
name: aaa-game-repos
description: Index of 5 AAA game-dev repos — Jolt Physics, Terrain3D, Effekseer, Voxel Tools, Recast Navigation — which repo for which job and how they combine in a Godot/C++ AAA-style game pipeline. Use for AAA game with Claude Code, game engine stack choice, physics terrain particles voxel navmesh combo, open world Godot setup.
---

# AAA Game Repos — Combined Index

Five open-source building blocks from Boss's reference reel
"10 REPOS / AAA GAMES WITH CLAUDE CODE". Each has its own skill — load that skill
for details. These are libraries/tools, not agent skills; the skills are knowledge guides.

| Job | Repo | Skill | License |
|---|---|---|---|
| Rigid body physics, ragdoll, vehicles | github.com/jrouwe/JoltPhysics | jolt-physics | MIT |
| Heightmap terrain, sculpt/paint, foliage (Godot 4) | github.com/TokisanGames/Terrain3D | terrain3d-godot | MIT |
| Particle VFX authoring + runtime | github.com/effekseer/Effekseer | effekseer | MIT |
| Voxel/destructible/Minecraft-style terrain (Godot 4) | github.com/Zylann/godot_voxel | godot-voxel-tools | MIT |
| Navmesh generation + AI pathfinding/crowds | github.com/recastnavigation/recastnavigation | recast-navigation | Zlib |

## Which terrain? (most common confusion)
- Pretty open-world landscape, painted textures, foliage → **Terrain3D**
- Dig/build/destroy, caves, blocky or smooth volumetric → **Voxel Tools**
- Pick ONE per world area; running both everywhere wastes performance.

## AAA-style Godot 4 pipeline
1. **Engine**: Godot 4.x official build.
2. **Terrain**: Terrain3D addon (AssetLib) OR Voxel Tools (check GDExtension vs custom build).
3. **Physics**: Godot's built-in Jolt engine option (recent 4.x) for RigidBody3D stacking,
   vehicles, ragdolls — verify availability in your Godot version.
4. **AI navigation**: Godot NavigationServer3D (Recast-based) baked over terrain;
   raw Recast/Detour only for custom C++ engine work or crowd simulation beyond Godot's.
5. **VFX**: Effekseer editor for hero effects + matching Godot plugin/runtime;
   Godot GPUParticles3D for simple ambient particles.
6. **Content**: heightmaps from Gaea/World Machine → Terrain3D import;
   characters/props from Blender; audio via Godot buses.

## Custom C++ engine pipeline
Jolt (physics) + Recast/Detour (navmesh/crowd) + Effekseer runtime (VFX),
all CMake FetchContent/vcpkg, pin release tags. Terrain/voxel meshing is then
your own renderer work — Terrain3D/Voxel Tools are Godot-specific.

## Rules
- Pin versions everywhere; addon/plugin/runtime must match engine version.
- None of these are installed/compiled on Muse's VM and Godot is not installed there —
  building needs a project setup Boss approves (download sizes, export templates).
- Check each repo's license file before shipping; keep credits in game credits screen.
- Performance budget first: terrain LOD + foliage + physics bodies + particles
  together decide FPS; add one system at a time and profile.
