"""
Fairy Treehouse - Trunk Base Generator
Run this script inside Blender (Scripting workspace > Open > Run Script)

Generates the base trunk with:
- Organic irregular cylinder shape
- Bark displacement texture
- Arched doorway boolean cutout
- Hollow interior via Solidify modifier
- Alignment pegs on top
"""

import bpy
import math
from mathutils import Vector


def clear_scene():
    """Remove default objects."""
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)


def create_trunk_base():
    # --- Main trunk cylinder ---
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32,
        radius=0.075,  # 75mm radius = 150mm diameter
        depth=0.1,     # 100mm tall
        location=(0, 0, 0.05)
    )
    trunk = bpy.context.active_object
    trunk.name = "TrunkBase"

    # Go to edit mode to add organic deformation
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')

    # Add slight random displacement for organic feel
    bpy.ops.transform.vertex_random(offset=0.003)  # 3mm random offset

    bpy.ops.object.mode_set(mode='OBJECT')

    # --- Subdivision for smooth shape ---
    subsurf = trunk.modifiers.new(name="Subdivision", type='SUBSURF')
    subsurf.levels = 2
    subsurf.render_levels = 2

    # --- Bark texture displacement ---
    # Create a texture for bark
    bark_tex = bpy.data.textures.new("BarkTexture", type='MUSGRAVE')
    bark_tex.musgrave_type = 'FBM'
    bark_tex.noise_scale = 0.3
    bark_tex.noise_intensity = 1.0

    displace = trunk.modifiers.new(name="BarkDisplace", type='DISPLACE')
    displace.texture = bark_tex
    displace.strength = 0.003  # 3mm displacement
    displace.mid_level = 0.5

    # --- Doorway cutout ---
    # Create an arch shape for the door
    bpy.ops.mesh.primitive_cube_add(
        size=1,
        location=(0.075, 0, 0.03)  # Position at edge of trunk
    )
    door_cutter = bpy.context.active_object
    door_cutter.name = "DoorCutter"
    door_cutter.scale = (0.025, 0.02, 0.03)  # 50mm wide, 40mm deep, 60mm tall

    # Add a top sphere to make it an arch
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=0.025,
        location=(0.075, 0, 0.06)
    )
    arch_top = bpy.context.active_object
    arch_top.name = "ArchTop"
    arch_top.scale = (1, 0.8, 0.6)

    # Join arch top with door cutter
    bpy.ops.object.select_all(action='DESELECT')
    door_cutter.select_set(True)
    arch_top.select_set(True)
    bpy.context.view_layer.objects.active = door_cutter
    bpy.ops.object.join()

    # Apply boolean to cut doorway
    bpy.context.view_layer.objects.active = trunk
    bool_mod = trunk.modifiers.new(name="DoorBoolean", type='BOOLEAN')
    bool_mod.operation = 'DIFFERENCE'
    bool_mod.object = door_cutter

    # Hide the cutter (delete after applying if desired)
    door_cutter.hide_set(True)
    door_cutter.hide_render = True

    # --- Solidify (make it hollow) ---
    solidify = trunk.modifiers.new(name="Solidify", type='SOLIDIFY')
    solidify.thickness = 0.003  # 3mm wall thickness
    solidify.offset = -1  # Solidify inward

    # --- Alignment pegs on top ---
    peg_positions = [
        (0.03, 0.03),   # Front-right
        (-0.03, 0.03),  # Front-left
        (-0.03, -0.03), # Back-left
    ]

    for i, (x, y) in enumerate(peg_positions):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=16,
            radius=0.0025,  # 2.5mm radius = 5mm diameter
            depth=0.008,    # 8mm tall
            location=(x, y, 0.104)  # Just above trunk top
        )
        peg = bpy.context.active_object
        peg.name = f"AlignPeg_{i+1}"

        # Add chamfer on top
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='DESELECT')

        # Select top face for slight bevel
        bpy.ops.object.mode_set(mode='OBJECT')

    # --- Root details at bottom ---
    root_count = 5
    for i in range(root_count):
        angle = (2 * math.pi / root_count) * i
        x = math.cos(angle) * 0.07
        y = math.sin(angle) * 0.07

        bpy.ops.mesh.primitive_cylinder_add(
            vertices=8,
            radius=0.015,
            depth=0.04,
            location=(x, y, 0.005)
        )
        root = bpy.context.active_object
        root.name = f"Root_{i+1}"
        root.scale = (1.5, 0.8, 1)

        # Tilt the root outward
        root.rotation_euler = (
            math.cos(angle) * 0.4,
            math.sin(angle) * 0.4,
            angle
        )

    # Select all and organize
    bpy.ops.object.select_all(action='DESELECT')
    trunk.select_set(True)
    bpy.context.view_layer.objects.active = trunk

    print("Trunk Base generated successfully!")
    print("Next steps:")
    print("  1. Apply modifiers in order (Subdivision > Displace > Boolean > Solidify)")
    print("  2. Join root objects to trunk (select roots + trunk, Ctrl+J)")
    print("  3. Use Sculpt Mode to refine bark and root shapes")
    print("  4. Check with 3D Print Toolbox for manifold issues")
    print("  5. Export as STL when ready")


if __name__ == "__main__":
    clear_scene()
    create_trunk_base()
