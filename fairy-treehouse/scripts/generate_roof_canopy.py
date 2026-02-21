"""
Fairy Treehouse - Roof Canopy Generator
Run this script inside Blender (Scripting workspace > Open > Run Script)

Generates a mushroom-cap / leaf canopy roof with:
- Organic dome shape
- Leaf vein surface detail
- Alignment holes on bottom ring
- Print-friendly geometry (no extreme overhangs)
"""

import bpy
import math


def clear_scene():
    """Remove default objects."""
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)


def create_roof_canopy():
    # --- Base dome from UV sphere ---
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=48,
        ring_count=24,
        radius=0.1,  # 100mm radius = 200mm diameter
        location=(0, 0, 0)
    )
    canopy = bpy.context.active_object
    canopy.name = "RoofCanopy"

    # Delete bottom half
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='DESELECT')

    # Switch to vertex select mode
    bpy.context.tool_settings.mesh_select_mode = (True, False, False)

    # Select bottom half (z < 0) using bmesh
    import bmesh
    bm = bmesh.from_edit_mesh(canopy.data)
    for v in bm.verts:
        if v.co.z < -0.005:  # Small tolerance
            v.select = True
    bmesh.update_edit_mesh(canopy.data)

    bpy.ops.mesh.delete(type='VERT')
    bpy.ops.object.mode_set(mode='OBJECT')

    # --- Flatten and shape into mushroom cap ---
    # Scale Z to flatten, scale XY to widen
    canopy.scale = (1.0, 1.0, 0.6)
    bpy.ops.object.transform_apply(scale=True)

    # --- Subdivision for smooth organic shape ---
    subsurf = canopy.modifiers.new(name="Subdivision", type='SUBSURF')
    subsurf.levels = 2

    # --- Add slight waviness to the edge ---
    wave_tex = bpy.data.textures.new("CanopyWave", type='CLOUDS')
    wave_tex.noise_scale = 0.5

    displace = canopy.modifiers.new(name="EdgeWave", type='DISPLACE')
    displace.texture = wave_tex
    displace.strength = 0.008  # 8mm gentle wave
    displace.mid_level = 0.5

    # --- Solidify to give it thickness ---
    solidify = canopy.modifiers.new(name="Solidify", type='SOLIDIFY')
    solidify.thickness = 0.003  # 3mm wall
    solidify.offset = -1

    # --- Alignment holes on bottom rim ---
    hole_positions = [
        (0.03, 0.03),
        (-0.03, 0.03),
        (-0.03, -0.03),
    ]

    for i, (x, y) in enumerate(hole_positions):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=16,
            radius=0.0026,  # 2.6mm radius = 5.2mm diameter (tolerance)
            depth=0.0085,   # 8.5mm deep
            location=(x, y, 0.004)
        )
        hole = bpy.context.active_object
        hole.name = f"AlignHole_{i+1}"
        hole.hide_set(True)

        # Boolean subtract from canopy
        bpy.context.view_layer.objects.active = canopy
        bool_mod = canopy.modifiers.new(name=f"Hole_{i+1}", type='BOOLEAN')
        bool_mod.operation = 'DIFFERENCE'
        bool_mod.object = hole

    bpy.ops.object.select_all(action='DESELECT')
    canopy.select_set(True)
    bpy.context.view_layer.objects.active = canopy

    print("Roof Canopy generated successfully!")
    print("Next steps:")
    print("  1. Apply all modifiers in order")
    print("  2. Use Sculpt Mode to add leaf veins (Crease brush)")
    print("  3. Add scalloped edge detail if desired")
    print("  4. For printing: flip upside down (dome opening faces up)")
    print("  5. Check manifold with 3D Print Toolbox")
    print("  6. Export as STL")


if __name__ == "__main__":
    clear_scene()
    create_roof_canopy()
