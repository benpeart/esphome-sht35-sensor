# Enclosure

A two-part, 3D-printable box for the D1 mini protoboard shield and the SHT35 module. It is designed for good air
circulation around the sensor, so the sensor does not read high because of the D1 mini's heat.

> **Status: first draft, updated to the as-built shield.** The geometry was built and checked in CAD (each feature was checked against its calculated
> volume, and the box resizes correctly when parameters change). It has **not been printed or test-fitted**. The
> board's outline, hole pattern and hole size were estimated from a photograph, not measured with calipers, and the
> D1 mini's height and USB position are assumptions. Measure your own board and adjust the parameters before printing.

## Files

| File | Use |
|---|---|
| `enclosure/sht35-enclosure.sc` | Parametric design for SolidCraft (edit the parameters, then re-export) |
| `enclosure/sht35-enclosure.step` | CAD interchange file, base and lid only |
| `enclosure/sht35-enclosure-with-parts.step` | The same plus stand-in models of the perfboard, D1 mini and SHT35, for checking fit |
| `enclosure/sht35-enclosure-base.stl` | Base, ready to slice |
| `enclosure/sht35-enclosure-lid.stl` | Lid, ready to slice (printed plate-down) |

## Design

Default outer size is 91.0 x 45.5 mm. The base is 29.6 mm tall including the 6 mm feet, and 31.6 mm with the lid on.

- **Standoffs:** four for the perfboard, 5.5 mm wide and 5 mm tall, centred on the shield's corner mounting holes
  (44.45 x 31.75 mm apart), plus two more of the same size for the sensor module (see below). Each has a 1.7 mm pilot
  hole, 4 mm deep, for an M2 self-tapping screw.
- **Elevation:** four hemispherical feet (radius `feet_h`, domed side down) lift the floor 6 mm off the surface. Slots through the floor under the D1 mini and
  in the sensor bay let air in from below.
- **Two bays:** a full-height 2 mm baffle separates the D1 mini bay (left) from the sensor bay (right). Only a
  12 x 11 mm notch joins them, for the sensor's cable (wide enough for a flat 4-way ribbon, 10 mm, lying flat). Heat from the D1 mini rises out through its own lid slots instead
  of drifting across the sensor.
- **Sensor mount:** the module lies flat, component side up, on two 5 mm standoffs and is held by two M2 screws through
  its own two mounting holes, so it cannot work loose. Its header edge faces the baffle, and the right-angle header's
  pins run flat toward it, at the same height as the perfboard header (about 15.9 mm above the table), so a flat ribbon
  can run level between the two plugs. The module is 5 mm above the floor with air under and over it, and the bay's
  floor slots stop short of the standoffs so the standoffs sit on solid floor. The bay is `plug_len` + 1 mm deeper than
  the module for the plug.
- **Vents:** vertical slots in the front and back walls and the right end wall, slots in the floor, and slots in the lid
  over both bays.
- **USB cutout:** 12 x 10 mm in the left wall, for the D1 mini's USB end, which overhangs the shield's left edge. The
  D1 mini's micro-USB socket is on the underside of its PCB, so the cutout starts 4 mm below the board's top face
  (`usb_z_off`) to let a plug in.
- **Lid:** a plate with an inner lip that fits inside the base walls with 0.25 mm clearance, plus two small detent
  bumps that click into matching grooves in the base walls. The lip is opened where the baffle passes. The lid is placed
  beside the base in the CAD file and prints plate-down, lip up.

## Parameters

All of these are user parameters in the `.sc` file. Lengths are in mm.

| Parameter | Default | Meaning |
|---|---|---|
| `board_w`, `board_d`, `board_t` | 50.5, 38.5, 1.6 | Shield outline (X, Y) and thickness. Estimated from a photo |
| `hole_dx`, `hole_dy` | 44.45, 31.75 | Corner hole spacing in X and Y. Estimated from a photo |
| `usb_ov` | 1.5 | How far the D1 mini's USB end overhangs the shield's left edge. Read from a photo of the built board (the D1 mini's pins are in the shield's columns 2 to 9), good to about 1 mm |
| `usb_w`, `usb_h`, `usb_z_off` | 12, 10, -4 | USB cutout width, height, and the height of its bottom edge relative to the board's top face |
| `stack_h` | 12 | Height of the tallest part above the board's top face. Assumed |
| `standoff_h`, `standoff_d` | 5, 5.5 | Standoff height and diameter |
| `pilot_d`, `pilot_depth` | 1.7, 4 | Screw pilot hole in each standoff |
| `wall`, `floor_t` | 2, 2 | Wall and floor thickness |
| `feet_h`, `foot_d`, `foot_inset` | 6, 12, 8 | Foot height, which is also the hemisphere's radius, its diameter (`foot_d` = 2 x `feet_h`, for reference only), and the distance of the foot centres from the corners. Keep `foot_inset` at or above `feet_h` |
| `end_clr`, `side_clr`, `top_clr` | 1, 1.5, 3 | Clearance between the board and the walls, and above the tallest part |
| `mod_w`, `mod_h`, `mod_t` | 12, 11.2, 1.6 | Sensor module size across the header row (`mod_w`), along the pins (`mod_h`) and PCB thickness. The bay length follows `mod_w`. Measured from the seller's photo, not calipers |
| `sht_hole_d`, `sht_hole_dy`, `sht_hole_in` | 2, 9, 1.7 | The module's mounting holes: diameter, spacing across the module, and distance of their centres from the edge opposite the header. Estimated from the seller's photo, so check them against the real board |
| `sht_chip_in` | 3.3 | Distance of the sensor chip's centre from that same edge (reference model only) |
| `hdr_d`, `plug_len` | 2.7, 14 | Depth of the module's header body along its edge, and the length of the Dupont plug that fits on it |
| `baffle_t`, `bay_clr` | 2, 4 | Baffle thickness, and the free space between the module and the end wall |
| `notch_w`, `notch_h` | 12, 11 | Cable notch in the baffle (width, and height above the floor) |
| `vent_w`, `vent_pitch`, `vent_l` | 2.5, 5, 16 | Vent slot width, pitch and floor slot length |
| `slot_z`, `slot_h` | 3, 12 | Height of the wall slots above the floor, and their length |
| `n_floor_a`, `n_wall_a`, `n_wall_b`, `n_side` | 9, 8, 5, 5 | Slot counts (floor, D1 bay walls, sensor bay walls, end wall) |
| `lid_t`, `lip_h`, `lip_t`, `lip_tol` | 2, 4, 1.5, 0.25 | Lid plate and lip thickness, lip height and fit clearance |
| `cab_hx`, `cab_hy`, `cab_hh` | board_x0 + 41.7, board_y0 + 9.1, 2.5 | Cable header: X of the pin row's centre, Y of the body's back face (pins point +Y), and the plastic height. The defaults put the tails in the shield's columns 14 to 17, row 10, as built; they follow the shield, not the box |
| `lid_gap` | 10 | Gap between the parts in the CAD layout only |

Parameter `hole_d` is recorded for reference but does not drive any geometry (the standoff hole is `pilot_d`, and the box
is as tall as the board stack needs). The sensor bay's floor has five slots, at fixed lengths in their features: two at 7 mm either side of the centre line (18.5 mm
long, stopping before the sensor standoffs), one on the centre line between the standoffs (25.5 mm) and two at 14 mm
either side (15 mm long, stopping before the corner feet). The derived values (`int_x`, `out_x`, `rim_z` and so on)
are computed from the ones above; change the inputs, not the derived values.

## Reference models (checking fit)

The `.sc` file also contains stand-in models, named `Ref_Perfboard`, `wemos_d1_mini_light`, `Ref_D1pins`, `Ref_SHT35` and `Ref_Dupont`,
placed as they would sit in the box. Apart from the D1 mini they are **simple approximations, not manufacturer CAD**:
sizes come from the photos and typical SHT3x module dimensions. Hide or delete them before exporting parts to print (the `.stl`
and print `.step` files already leave them out).

- Perfboard: `board_w` x `board_d`, with the four corner holes, on the standoffs.
- D1 mini (`wemos_d1_mini_light`): the WeMos D1 mini 3D model from the KiCad library (simplified, about 35 x 26 mm,
  with the micro-USB socket on the **underside** of the PCB as on the real board, plus the shield can and the antenna
  end), imported from STEP and placed `d1_lift` (2.5 mm) above the perfboard, USB end overhanging the left edge. The
  2 x 8 header pins (`Ref_D1pins`) are my own simple boxes, placed to match the model's pin holes. Its top is about
  7.6 mm above the perfboard, so the assumed `stack_h` of 12 mm leaves about 4.4 mm to spare; you could go down to
  about 10 mm if the D1 mini sits on header pins as modelled, and keep 12 mm or more if you use sockets. The model has
  no components on the underside other than the USB socket (the real board has the CH340 chip and others, under 2 mm
  tall), so check the clearance to the perfboard with the real part.
  Source of the model: `wemos_d1_mini_light.step` from the KiCad `kicad-packages3D` library (merge request 367,
  commit `a4dbadf`, 84,228 bytes, a FreeCAD export dated 2018). KiCad's 3D libraries carry a Creative Commons licence
  (CC-BY-SA 4.0, with an exception for designs); check it before publishing files that contain the model.
- Cable header (`Ref_Hdr`, `Ref_HdrPlug`): a 4-pin 2.54 mm **right-angle** male header soldered to the perfboard and lying
  flat. Its row of tails runs along X so they line up with the perfboard's hole rows, and its pins point toward +Y (the
  notch line), with a female plug on them (10.16 x 2.54 x 8.5 mm). `cab_hx` is the centre of the row in X (41.7 mm from the shield's left edge, as built) and
  `cab_hy` is the header body's back face in Y (9.1 mm from the shield's front edge, so the tails sit in hole row 10); it sits on the perfboard to the right of the D1 mini. The four
  tails go through the perfboard (3 mm below it) and are wire-wrapped to the D1 mini's 3V3, G, D2 (SDA) and D1 (SCL)
  pins. A right-angle header keeps the cable low: the plug is at about 15 mm, well inside the baffle notch's 8 to 23 mm
  height. The cable itself is not modelled. The plug is flat (10 mm wide in X), so the ribbon leaves it flat. Turn it
  toward +X with a 45 degree fold (the usual way to turn a flat ribbon 90 degrees without twisting it), and it then runs
  flat through the 12 mm notch to the sensor's plug, which is also flat and at the same height.
- SHT35: 12 x 11.2 x 1.6 mm, with its two mounting holes, lying flat on the sensor standoffs. The model follows the seller's
  photos: a right-angle 4-pin header on the front face at one edge, its pins pointing out of the board's edge toward the
  baffle, with a female Dupont plug (the grey block) on them, and the sensor chip (about 3 mm square) a little in from the
  opposite edge, between the two holes. The holes are about 9 mm apart, 1.5 mm in from the side edges and 1.7 mm from the
  edge opposite the header. These are read off a product photo, so check them with calipers before you print.

## Printing

- Print the base upright (feet down) and the lid plate-down. The domed feet touch the bed at a point, so use a brim or
  a raft to hold them (or add a small flat to each tip), and expect the lowest layers of each dome to look stepped. This has not been tried.
- PETG is a better choice than PLA if the box will be warm, for example in a sunny window or near a boiler. A layer height
  of 0.2 mm and two or three perimeters are sensible starting points.
- Tune `lip_tol` for your printer if the lid is too tight or too loose. The detent bumps engage only about 0.15 mm, so
  they give a light click, not a firm lock. Add a screw or a dab of tape if you need more retention.
- Fasten the shield with four M2 self-tapping screws (about 6 mm long) through its corner holes, and the sensor module with
  two M2 self-tapping screws (about 5 mm long: the PCB is 1.6 mm, the pilot holes are 4 mm deep). Do not overtighten them,
  and do not use a screw head wider than about 4 mm near the sensor chip.

## Fitting the sensor

Solder a right-angle 4-pin header onto the perfboard and wire-wrap each of its pins to the matching D1 mini pin (3V3, G,
D2 for SDA, D1 for SCL). Screw the sensor module flat on its two standoffs, component side up, with its header edge toward
the baffle. Then connect the two plugs with a short flat four-way ribbon: fold it 45 degrees at the perfboard header,
run it through the baffle notch, and plug it onto the module's pins. Check that the wires go to the same pin names at
both ends (VCC, GND, SDA, SCL), and keep the wires clear of the sensor chip.

## Checks and limits

| What | State |
|---|---|
| Each CAD feature matched its calculated volume (lid 7,916.0 mm3; the base is 20,427.3 mm3 with the domed feet, the sensor standoffs and the extra bay vents; these are the values the CAD reports after the as-built update, not independently recalculated) | Checked |
| Box resizes correctly when `board_w`, `stack_h` or `mod_w` change | Checked in CAD |
| Interference of the perfboard, D1 mini, header and SHT35 stand-in models with the box | Checked after the as-built update: no overlap with the base or lid. Among the stand-ins themselves, the header tails pass into the perfboard and the plugs sit on their pins (expected), and the KiCad D1 mini's USB socket dips 0.35 mm into the perfboard's left edge (see below) |
| Lid-on-base interference in the assembled position | Not checked |
| Print, fit, lid tolerance, detent engagement | Not tested |
| Board outline, hole size and positions, D1 mini height, USB position | Estimated, not measured. The D1 mini overhang and header position were updated from photos of the built board (top view and an oblique view, scaled from the 2.54 mm hole pitch), good to about 1 mm; the D1 mini's height above the shield was not re-measured |
| Effect of the sensor bay on temperature readings | Not measured |
