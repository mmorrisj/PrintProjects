# Fairy Treehouse - 3D Print Design Guide

## Overview
A multi-part fairy treehouse designed for kids ages 9-12. Modular pieces
that snap/slot together, printed on a standard Ender 3 (build volume 220x220x250mm).

---

## Design Constraints (Ender Printer)

| Parameter              | Value                  |
|------------------------|------------------------|
| Build volume           | 220 x 220 x 250 mm    |
| Nozzle diameter        | 0.4 mm (standard)     |
| Min wall thickness     | 1.2 mm (3 perimeters) |
| Min detail size        | ~0.8 mm                |
| Layer height           | 0.2 mm (standard)     |
| Recommended infill     | 15-20% for structural  |
| Material               | PLA (kid-safe, easy)   |

---

## Parts Breakdown

The treehouse is split into printable modules that fit within the Ender build plate:

### 1. Tree Trunk Base (trunk-base)
- **Size:** ~150mm diameter x 100mm tall
- **Description:** Hollow trunk with textured bark, root details at the bottom,
  and a small arched doorway (~40mm wide x 60mm tall).
- **Blender tips:**
  - Start with a cylinder (32 segments). Scale unevenly on X/Y for organic shape.
  - Use Proportional Editing (O key) to wobble vertices for a natural look.
  - Add bark texture with a Displace modifier using a Musgrave texture (scale ~3.0, strength ~2mm).
  - Boolean-cut the doorway from a scaled cube/arch shape.
  - Shell it hollow using Solidify modifier (thickness 2.5-3mm).

### 2. Tree Trunk Mid-Section (trunk-mid)
- **Size:** ~140mm diameter x 120mm tall
- **Description:** Continuation of the trunk with a window cutout and
  a spiral staircase wrapping around the outside.
- **Blender tips:**
  - Model the stair steps as a helix: use an Array modifier on a single step
    combined with an Empty rotating 15-20 degrees per step.
  - Window: Boolean-cut a rounded rectangle. Add a cross-frame inside (two thin cylinders).
  - Include alignment pegs at top and bottom (cylindrical posts, 5mm diameter x 8mm tall,
    with matching 5.2mm holes for tolerance).

### 3. Main Room / Platform (room-platform)
- **Size:** ~200mm x 200mm x 80mm
- **Description:** The main living space. Circular floor with railing,
  open on one side for access. Sits on top of the trunk.
- **Blender tips:**
  - Floor: Flattened cylinder, 3mm thick.
  - Railing: Use a curve circle + bevel object (small circle profile, ~3mm).
  - Add small details: a tiny table, mushroom stools (separate prints recommended).

### 4. Roof / Canopy (roof-canopy)
- **Size:** ~200mm x 200mm x 100mm
- **Description:** Organic leaf/mushroom-cap shaped roof.
  Overhangs should stay under 45 degrees or use built-in supports.
- **Blender tips:**
  - Start with a UV Sphere, delete the bottom half.
  - Scale and sculpt into an organic mushroom/leaf canopy shape.
  - Use Sculpt Mode with the Grab and Inflate brushes for organic forms.
  - Add leaf vein details with the Crease brush.
  - Keep overhangs under 45 degrees to minimize support material.

### 5. Branch Balcony (branch-balcony)
- **Size:** ~180mm x 80mm x 60mm
- **Description:** A thick branch extending out with a small balcony/lookout
  platform at the end. Attaches to trunk-mid via slot joint.
- **Blender tips:**
  - Start with a curve path, give it a circular bevel profile (taper toward the tip).
  - Convert to mesh, then add the platform at the end.
  - Slot joint: rectangular tab (10mm x 5mm x 15mm) with matching pocket in trunk.

### 6. Accessories (print separately)
- **Ladder:** Thin rungs between two rails (~60mm tall). Print flat on the bed.
- **Mushroom stools:** Simple lathe shapes (~15mm tall). Quick prints.
- **Fairy door detail:** Ornate door piece that glues onto the doorway.
- **Lanterns:** Tiny hanging lanterns (~10mm). Best printed at 0.12mm layer height.
- **Leaf shutters:** For the windows.

---

## Assembly System

All major parts connect using one of these methods:

### Peg-and-Hole Joints
- Peg: 5.0mm diameter, 8mm tall, with 0.5mm chamfer on top
- Hole: 5.2mm diameter, 8.5mm deep (0.2mm tolerance for PLA)
- Place 3-4 pegs per joint, asymmetrically to prevent wrong orientation

### Slot Joints (for branches)
- Tab: 10mm x 5mm cross-section, 15mm deep
- Slot: 10.4mm x 5.4mm (0.2mm tolerance per side)

### Friction Fit
- Designed to hold together for play but come apart for storage
- If too loose: dab of white glue
- If too tight: light sanding or file

---

## Blender Workflow Summary

1. **Set units:** Edit > Preferences > Add-ons > enable "Mesh: 3D Print Toolbox".
   Set scene units to Millimeters (Scene Properties > Units > Metric, scale 0.001).

2. **Model each part** as a separate Blender file or collection.

3. **Check printability:** Use 3D Print Toolbox (in sidebar, N panel):
   - Check for non-manifold edges
   - Check wall thickness (min 1.2mm)
   - Check overhangs > 45 degrees

4. **Export as STL:**
   - File > Export > STL
   - Check "Selection Only" if exporting one part
   - Scale: 1.0 (if modeled in mm)

5. **Slice in Cura/PrusaSlicer** (see print-settings.md)

---

## Recommended Print Order
1. trunk-base (foundation piece, test fit and tolerances)
2. trunk-mid (verify peg alignment works)
3. room-platform
4. roof-canopy
5. branch-balcony
6. Accessories (fun quick prints between big pieces)

---

## Scale Reference
- Fairy figure height: ~50-60mm (roughly 1:30 scale)
- Doorway: ~40mm wide x 60mm tall
- Total assembled height: ~400-450mm (~16-18 inches)
- Total assembled width: ~250mm (~10 inches) with balcony
