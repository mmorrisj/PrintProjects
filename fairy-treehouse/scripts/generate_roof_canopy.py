"""
Fairy Treehouse - Roof Canopy Generator
Run this script inside Blender 5.0 (Scripting workspace > Open > Run Script)

Generates a mushroom-cap / leaf canopy roof with:
- Organic dome shape (bottom half removed)
- Waviness texture for organic edge
- Alignment holes on bottom ring
- Print-friendly geometry (no extreme overhangs)

Uses bpy.data / bmesh API instead of bpy.ops where possible to avoid context errors.
"""

import bpy
import bmesh
import math


def clear_scene():
    """Remove all objects using data-level API (no context needed)."""
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for mesh in list(bpy.data.meshes):
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)
    for tex in list(bpy.data.textures):
        if tex.users == 0:
            bpy.data.textures.remove(tex)


def create_half_sphere_mesh(name, segments, rings, radius):
    """Create upper half of a UV sphere using bmesh."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(
        bm,
        u_segments=segments,
        v_segments=rings,
        radius=radius,
    )

    # Delete bottom half vertices (z < small tolerance)
    verts_to_delete = [v for v in bm.verts if v.co.z < -0.005]
    bmesh.ops.delete(bm, geom=verts_to_delete, context='VERTS')

    # Flatten into mushroom cap shape: scale Z by 0.6
    for v in bm.verts:
        v.co.z *= 0.6

    bm.to_mesh(mesh)
    bm.free()
    return mesh


def create_cylinder_mesh(name, vertices, radius, depth):
    """Create a cylinder mesh using bmesh."""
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


def link_object(mesh, name, location=(0, 0, 0)):
    """Create an object from a mesh and link it to the scene."""
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    bpy.context.collection.objects.link(obj)
    return obj


def create_roof_canopy():
    # --- Base dome (upper half sphere, flattened) ---
    canopy_mesh = create_half_sphere_mesh(
        "RoofCanopyMesh",
        segments=48,
        rings=24,
        radius=0.1,
    )
    canopy = link_object(canopy_mesh, "RoofCanopy", location=(0, 0, 0))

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
        hole_mesh = create_cylinder_mesh(
            f"HoleMesh_{i+1}",
            vertices=16,
            radius=0.0026,  # 5.2mm diameter (tolerance for 5mm pegs)
            depth=0.0085,
        )
        hole = link_object(hole_mesh, f"AlignHole_{i+1}", location=(x, y, 0.004))
        hole.hide_set(True)

        # Boolean subtract from canopy
        bpy.context.view_layer.objects.active = canopy
        bool_mod = canopy.modifiers.new(name=f"Hole_{i+1}", type='BOOLEAN')
        bool_mod.operation = 'DIFFERENCE'
        bool_mod.object = hole

    # Select canopy as active
    for obj in bpy.data.objects:
        obj.select_set(False)
    canopy.select_set(True)
    bpy.context.view_layer.objects.active = canopy

    print("=" * 50)
    print("Roof Canopy generated successfully!")
    print("=" * 50)
    print("Next steps:")
    print("  1. Apply all modifiers in order (Subdivision > Displace > Solidify > Booleans)")
    print("  2. Use Sculpt Mode to add leaf veins (Crease brush)")
    print("  3. Add scalloped edge detail if desired")
    print("  4. For printing: flip upside down (dome opening faces up)")
    print("  5. Check manifold with 3D Print Toolbox")
    print("  6. Export as STL")


if __name__ == "__main__":
    clear_scene()
    create_roof_canopy()
