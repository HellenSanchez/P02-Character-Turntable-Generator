# Import Maya commands and PySide6 modules.
import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore

# Get the selected 3D models.
def get_selected_3d_models():
    selected_3d_models = cmds.ls(selection=True)

    if not selected_3d_models:
        cmds.warning("Please select a 3D model.")

    return selected_3d_models

# Automatically group the selected 3D models.
def group_selected_3d_models():
    selected_3d_models = get_selected_3d_models()

    if not selected_3d_models:
        return

    model_group = cmds.group(
        selected_3d_models,
        name="model_GRP"
    )

    return model_group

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

# Create the 3D Model Turntable Generator GUI.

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
