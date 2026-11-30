# Import Maya commands and PySide6 modules.
import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore

# Get the 3D objects selected by the user.
def get_selected_objects():
    selected_objects = cmds.ls(selection=True)

    if not selected_objects:
        cmds.warning("Please select an object.")

    return selected_objects

# Automatically group the selected objects.
def group_selected_objects():
    selected_objects = get_selected_objects()

    if not selected_objects:
        return

    object_group = cmds.group(
        selected_objects,
        name="object_GRP"
    )

    return object_group

# Create a circular turntable platform.
def create_turntable_platform():
    platform = cmds.polyCylinder(
        radius=3,
        height=0.2,
        name="turntablePlatform"
    )

    return platform

# Create a 360-degree rotation animation.
# Allow the user to adjust the rotation duration.

# Automatically create a camera.
# Allow the user to adjust the camera distance and angle.

# Create a three-point lighting setup.
# Allow the user to adjust light intensity.
# Allow the user to enable or disable individual lights.

# Allow the user to change the background color.
# Add an option to enable or disable the ground plane.

# Create the Character Turntable Generator GUI.

# Add an input field for rotation duration.
# Add an input field for camera distance.
# Add an input field for camera angle.
# Add a slider for light intensity.
# Add checkboxes for individual lights.
# Add a color selection option.
# Add a checkbox for the ground plane.

# Add a Create Turntable button.
# Add a Create Camera button.
# Add a Setup Lighting button.
# Add a Preview Animation button.
# Add a Reset Settings button.

# Connect the GUI buttons and settings to their corresponding functions.

# Test the tool with a 3D model.
# Fix bugs and improve the interface.
