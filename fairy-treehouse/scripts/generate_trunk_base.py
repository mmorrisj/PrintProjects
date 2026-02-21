"""
Fairy Treehouse - Trunk Base Generator
Run this script inside Blender 5.0 (Scripting workspace > Open > Run Script)

Generates the base trunk with:
- Organic irregular cylinder shape
- Bark displacement texture
- Arched doorway boolean cutout
- Hollow interior via Solidify modifier
- Alignment pegs on top

Uses bpy.data API instead of bpy.ops where possible to avoid context errors.
"""

import bpy
import bmesh
import math
import random
from mathutils import Vector


def clear_scene():
    """Remove all objects using data-level API (no context needed)."""
    # Remove all objects
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    # Clean up orphan meshes
    for mesh in list(bpy.data.meshes):
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)
    for tex in list(bpy.data.textures):
        if tex.users == 0:
            bpy.data.textures.remove(tex)


def create_cylinder_mesh(name, vertices, radius, depth):
    """Create a cylinder mesh using bmesh (no bpy.ops needed)."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        segments=vertices,
        radius1=radius,
        radius2=radius,
        depth=depth,
        cap_ends=True,
        cap_tris=False,
    )
    bm.to_mesh(mesh)
    bm.free()
    return mesh


def create_uv_sphere_mesh(name, segments, rings, radius):
    """Create a UV sphere mesh using bmesh."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(
        bm,
        u_segments=segments,
        v_segments=rings,
        radius=radius,
    )
    bm.to_mesh(mesh)
    bm.free()
    return mesh


def create_cube_mesh(name, size):
    """Create a cube mesh using bmesh."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=size)
    bm.to_mesh(mesh)
    bm.free()
    return mesh


def link_object(mesh, name, location=(0, 0, 0)):
    """Create an object from a mesh and link it to the scene."""
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    bpy.context.collection.objects.link(obj)
    return obj


def add_organic_noise(obj, seed=42, amount=0.003):
    """Add random vertex displacement for organic feel using bmesh."""
    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    rng = random.Random(seed)
    for v in bm.verts:
        v.co.x += rng.uniform(-amount, amount)
        v.co.y += rng.uniform(-amount, amount)
        v.co.z += rng.uniform(-amount * 0.5, amount * 0.5)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def create_trunk_base():
    # --- Main trunk cylinder ---
    trunk_mesh = create_cylinder_mesh("TrunkBaseMesh", vertices=32, radius=0.075, depth=0.1)
    trunk = link_object(trunk_mesh, "TrunkBase", location=(0, 0, 0.05))

    # Add organic vertex noise
    add_organic_noise(trunk, seed=42, amount=0.003)

    # --- Subdivision for smooth shape ---
    subsurf = trunk.modifiers.new(name="Subdivision", type='SUBSURF')
    subsurf.levels = 2
    subsurf.render_levels = 2

    # --- Bark texture displacement ---
    bark_tex = bpy.data.textures.new("BarkTexture", type='CLOUDS')
    bark_tex.noise_scale = 0.3
    bark_tex.noise_depth = 3
    bark_tex.noise_type = 'HARD_NOISE'

    displace = trunk.modifiers.new(name="BarkDisplace", type='DISPLACE')
    displace.texture = bark_tex
    displace.strength = 0.003  # 3mm displacement
    displace.mid_level = 0.5

    # --- Doorway cutout ---
    door_mesh = create_cube_mesh("DoorCutterMesh", size=1.0)
    door_cutter = link_object(door_mesh, "DoorCutter", location=(0.075, 0, 0.03))
    door_cutter.scale = (0.025, 0.02, 0.03)

    # Arch top sphere
    arch_mesh = create_uv_sphere_mesh("ArchTopMesh", segments=16, rings=8, radius=0.025)
    arch_top = link_object(arch_mesh, "ArchTop", location=(0.075, 0, 0.06))
    arch_top.scale = (1, 0.8, 0.6)

    # Join arch into door cutter using bmesh
    # First apply scales
    bpy.context.view_layer.objects.active = door_cutter
    door_cutter.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    door_cutter.select_set(False)

    bpy.context.view_layer.objects.active = arch_top
    arch_top.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    arch_top.select_set(False)

    # Join: select both, make door_cutter active, join
    door_cutter.select_set(True)
    arch_top.select_set(True)
    bpy.context.view_layer.objects.active = door_cutter
    bpy.ops.object.join()
    # After join, door_cutter now contains both meshes
    door_cutter = bpy.context.view_layer.objects.active

    # Boolean to cut doorway
    bpy.context.view_layer.objects.active = trunk
    bool_mod = trunk.modifiers.new(name="DoorBoolean", type='BOOLEAN')
    bool_mod.operation = 'DIFFERENCE'
    bool_mod.object = door_cutter

    # Hide the cutter
    door_cutter.hide_set(True)
    door_cutter.hide_render = True

    # --- Solidify (hollow interior) ---
    solidify = trunk.modifiers.new(name="Solidify", type='SOLIDIFY')
    solidify.thickness = 0.003  # 3mm wall
    solidify.offset = -1

    # --- Alignment pegs on top ---
    peg_positions = [
        (0.03, 0.03),
        (-0.03, 0.03),
        (-0.03, -0.03),
    ]

    for i, (x, y) in enumerate(peg_positions):
        peg_mesh = create_cylinder_mesh(f"PegMesh_{i+1}", vertices=16, radius=0.0025, depth=0.008)
        peg = link_object(peg_mesh, f"AlignPeg_{i+1}", location=(x, y, 0.104))

    # --- Root details at bottom ---
    root_count = 5
    for i in range(root_count):
        angle = (2 * math.pi / root_count) * i
        x = math.cos(angle) * 0.07
        y = math.sin(angle) * 0.07

        root_mesh = create_cylinder_mesh(f"RootMesh_{i+1}", vertices=8, radius=0.015, depth=0.04)
        root = link_object(root_mesh, f"Root_{i+1}", location=(x, y, 0.005))
        root.scale = (1.5, 0.8, 1)
        root.rotation_euler = (
            math.cos(angle) * 0.4,
            math.sin(angle) * 0.4,
            angle,
        )

    # Deselect all
    for obj in bpy.data.objects:
        obj.select_set(False)
    trunk.select_set(True)
    bpy.context.view_layer.objects.active = trunk

    print("=" * 50)
    print("Trunk Base generated successfully!")
    print("=" * 50)
    print("Next steps:")
    print("  1. Apply modifiers in order (Subdivision > Displace > Boolean > Solidify)")
    print("  2. Select roots + pegs + trunk, then Ctrl+J to join")
    print("  3. Use Sculpt Mode to refine bark and root shapes")
    print("  4. Check with 3D Print Toolbox for manifold issues")
    print("  5. Export as STL when ready")


if __name__ == "__main__":
    clear_scene()
    create_trunk_base()
