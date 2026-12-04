"""Builds a reference model of the Pimoroni LiPo Amigo Pro in Fusion.

The model is built in the active design if it is empty; otherwise a new design
document is created.

Sources:
- Dimensional drawing:
  https://cdn.shopify.com/s/files/1/0174/1800/files/lipo_amigo_pro_drawing.png?v=1657728492
- Schematic (v1b):
  https://cdn.shopify.com/s/files/1/0174/1800/files/lipo_amigo_pro_schematic_v1b.pdf?v=1664454298

Coordinate system: the board's bottom-left corner (drawing orientation, USB-C at
the top) is at the origin. +Y runs toward the USB-C end, and +Z is the component
side. The board outline and mounting holes come from the drawing. Positions and
sizes marked "approx." were scaled from the drawing or use typical part sizes,
because the schematic does not list connector, button, or LED part numbers.
Check them with calipers.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # Fusion API lengths are in centimeters.

BOARD_W = 23.0
BOARD_L = 35.0
BOARD_T = 1.6  # Standard PCB thickness; not stated on the drawing.
CORNER_R = 0.75  # approx.

MOUNT_HOLE_D = 2.2  # M2 clearance
MOUNT_HOLES = [(2.5, BOARD_L - 2.5), (BOARD_W - 2.5, BOARD_L - 2.5), (2.5, 2.5)]

# Through-hole pads along the left edge, top (pin 1) to bottom (pin 10), per the
# schematic: GND, USB 5V, charge LED cathode, power LED anode, GND, switched
# output (VDEV), always-on output (VBAT), GND, power switch pin 1, power switch
# pin 2. Positions are approx.
EDGE_PAD_D = 1.0
EDGE_PAD_X = 1.4
EDGE_PAD_TOP_Y = 29.0
EDGE_PAD_PITCH = 2.54
EDGE_PAD_COUNT = 10

# USB-C receptacle at the top edge. The overhang makes the overall length 36 mm,
# matching Pimoroni's "36 x 23 x 7 mm including connectors".
USB_W, USB_D, USB_H, USB_R = 8.94, 7.35, 3.26, 1.0
USB_CX = 11.4  # approx.
USB_OVERHANG = 1.0  # approx.

# Side-entry JST-PH 2-pin connectors (J_LIPO and J_OUTPUT), openings facing the
# bottom edge. Centers are from the drawing. The footprint matches JST
# S2B-PH-SM4-TB: 7.95 mm wide including mounting tabs, 7.6 mm deep, 5.5 mm tall.
# The box is the overall envelope, so it is slightly larger than the housing.
JST_W, JST_D, JST_H = 7.95, 7.6, 5.5
JST_BAT_CX = 9.40
JST_DEV_CX = 18.40

# PWR tactile button and status LEDs (approx.).
BTN_CX, BTN_CY = 21.1, 27.3
BTN_W, BTN_L, BTN_H = 3.0, 4.0, 1.5
BTN_ACT_D, BTN_ACT_H = 1.5, 0.5
LED_W, LED_L, LED_H = 1.6, 0.8, 0.6
LED_ON = (21.35, 23.25)
LED_CHG = (21.35, 21.25)


def mm(v):
    return v * MM


def pt(x, y, z=0.0):
    return adsk.core.Point3D.create(mm(x), mm(y), mm(z))


def extrude(comp, profile, z0, height, name):
    inp = comp.features.extrudeFeatures.createInput(
        profile, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(mm(z0))
    )
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(height)))
    body = comp.features.extrudeFeatures.add(inp).bodies.item(0)
    body.name = name
    return body


def box(comp, name, x0, y0, x1, y1, z0, height):
    sketch = comp.sketches.add(comp.xYConstructionPlane)
    sketch.name = name
    sketch.sketchCurves.sketchLines.addTwoPointRectangle(pt(x0, y0), pt(x1, y1))
    return extrude(comp, sketch.profiles.item(0), z0, height, name)


def cylinder(comp, name, cx, cy, d, z0, height):
    sketch = comp.sketches.add(comp.xYConstructionPlane)
    sketch.name = name
    sketch.sketchCurves.sketchCircles.addByCenterRadius(pt(cx, cy), mm(d / 2))
    return extrude(comp, sketch.profiles.item(0), z0, height, name)


def fillet_edges_along(comp, body, axis, radius):
    edges = adsk.core.ObjectCollection.create()
    for edge in body.edges:
        geom = edge.geometry
        if isinstance(geom, adsk.core.Line3D):
            direction = geom.startPoint.vectorTo(geom.endPoint)
            direction.normalize()
            if abs(abs(direction.dotProduct(axis)) - 1.0) < 1e-6:
                edges.add(edge)
    if edges.count == 0:
        return
    fillets = comp.features.filletFeatures
    inp = fillets.createInput()
    r = adsk.core.ValueInput.createByReal(mm(radius))
    try:
        inp.edgeSetInputs.addConstantRadiusEdgeSet(edges, r, True)
    except AttributeError:
        inp.addConstantRadiusEdgeSet(edges, r, True)
    fillets.add(inp)


def build(comp):
    z_axis = adsk.core.Vector3D.create(0, 0, 1)
    y_axis = adsk.core.Vector3D.create(0, 1, 0)

    sketch = comp.sketches.add(comp.xYConstructionPlane)
    sketch.name = "PCB"
    sketch.sketchCurves.sketchLines.addTwoPointRectangle(pt(0, 0), pt(BOARD_W, BOARD_L))
    circles = sketch.sketchCurves.sketchCircles
    for x, y in MOUNT_HOLES:
        circles.addByCenterRadius(pt(x, y), mm(MOUNT_HOLE_D / 2))
    for i in range(EDGE_PAD_COUNT):
        y = EDGE_PAD_TOP_Y - i * EDGE_PAD_PITCH
        circles.addByCenterRadius(pt(EDGE_PAD_X, y), mm(EDGE_PAD_D / 2))
    board_profile = max(sketch.profiles, key=lambda p: p.areaProperties().area)
    pcb = extrude(comp, board_profile, 0, BOARD_T, "PCB")
    fillet_edges_along(comp, pcb, z_axis, CORNER_R)

    usb_y1 = BOARD_L + USB_OVERHANG
    usb = box(
        comp, "USB-C",
        USB_CX - USB_W / 2, usb_y1 - USB_D, USB_CX + USB_W / 2, usb_y1,
        BOARD_T, USB_H,
    )
    fillet_edges_along(comp, usb, y_axis, USB_R)

    for name, cx in (("JST-PH BAT", JST_BAT_CX), ("JST-PH DEVICE", JST_DEV_CX)):
        box(comp, name, cx - JST_W / 2, 0, cx + JST_W / 2, JST_D, BOARD_T, JST_H)

    box(
        comp, "PWR button",
        BTN_CX - BTN_W / 2, BTN_CY - BTN_L / 2, BTN_CX + BTN_W / 2, BTN_CY + BTN_L / 2,
        BOARD_T, BTN_H,
    )
    cylinder(comp, "PWR actuator", BTN_CX, BTN_CY, BTN_ACT_D, BOARD_T + BTN_H, BTN_ACT_H)

    for name, (cx, cy) in (("LED ON", LED_ON), ("LED CHG", LED_CHG)):
        box(
            comp, name,
            cx - LED_W / 2, cy - LED_L / 2, cx + LED_W / 2, cy + LED_L / 2,
            BOARD_T, LED_H,
        )


def target_design(app):
    """Returns the active design if it has no bodies yet, otherwise a new design."""
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None or design.rootComponent.bRepBodies.count > 0:
        app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
    return design


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = target_design(app)
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        design.fusionUnitsManager.distanceDisplayUnits = (
            adsk.fusion.DistanceUnits.MillimeterDistanceUnits
        )
        root = design.rootComponent
        root.name = "LiPo Amigo Pro"
        build(root)
        app.activeViewport.fit()
        ui.messageBox(
            "LiPo Amigo Pro model created.\n\n"
            'Save the document as "LiPo Amigo Pro" in the RX-2040 project.'
        )
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))
