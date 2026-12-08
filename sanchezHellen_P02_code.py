import maya.cmds as cmds
import math
from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance
import maya.OpenMayaUI as omui


def get_selected_3d_models():
    selected_3d_models = cmds.ls(selection=True)

    if not selected_3d_models:
        cmds.warning("Please select a 3D model.")

    return selected_3d_models


def group_selected_3d_models():
    selected_3d_models = get_selected_3d_models()

    if not selected_3d_models:
        return

    model_group = cmds.group(
        selected_3d_models,
        name="model_GRP"
    )

    return model_group


def create_turntable_platform():
    platform = cmds.polyCylinder(
        radius=3,
        height=0.2,
        name="turntablePlatform"
    )

    cmds.move(0, 0.105, 0, platform[0])

    return platform


def create_turntable_group():
    model_group = cmds.ls("model_GRP")
    platform = cmds.ls("turntablePlatform")

    if not model_group or not platform:
        cmds.warning(
            "Please create the model group and turntable platform first."
        )
        return

    turntable_group = cmds.group(
        model_group[0],
        platform[0],
        name="turntable_GRP"
    )

    return turntable_group


def create_rotation_animation(rotation_duration=5):

    turntable_group = cmds.ls("turntable_GRP")

    if not turntable_group:
        cmds.warning("Please create the turntable group first.")
        return

    end_frame = rotation_duration * 24

    cmds.setKeyframe(
        turntable_group[0],
        attribute="rotateY",
        value=0,
        time=1
    )

    cmds.setKeyframe(
        turntable_group[0],
        attribute="rotateY",
        value=360,
        time=end_frame
    )

    cmds.keyTangent(
        turntable_group[0],
        attribute="rotateY",
        inTangentType="linear",
        outTangentType="linear"
    )

    cmds.playbackOptions(
        min=1,
        max=end_frame,
        animationEndTime=end_frame
    )

    cmds.currentTime(1)


def create_camera(camera_distance=10, camera_angle=30):

    camera = cmds.camera(
        name="turntableCamera"
    )

    angle_radians = math.radians(camera_angle)

    horizontal_distance = camera_distance * math.cos(angle_radians)
    vertical_distance = camera_distance * math.sin(angle_radians)

    camera_x = horizontal_distance * 0.7071
    camera_y = vertical_distance
    camera_z = horizontal_distance * 0.7071

    cmds.setAttr(
        camera[0] + ".translateX",
        camera_x
    )

    cmds.setAttr(
        camera[0] + ".translateY",
        camera_y
    )

    cmds.setAttr(
        camera[0] + ".translateZ",
        camera_z
    )

    camera_target = cmds.spaceLocator(
        name="cameraTarget"
    )

    cmds.aimConstraint(
        camera_target[0],
        camera[0],
        aimVector=(0, 0, -1),
        upVector=(0, 1, 0),
        worldUpType="scene"
    )

    return camera


def create_three_point_lighting(light_intensity=5):

    if cmds.objExists("keyLight"):
        key_light_transform = "keyLight"
    else:
        key_light = cmds.pointLight(
            name="keyLight",
            intensity=light_intensity
        )

        key_light_transform = cmds.listRelatives(
            key_light,
            parent=True
        )[0]

    key_light_shapes = cmds.listRelatives(
        key_light_transform,
        shapes=True
    )

    if key_light_shapes:
        cmds.setAttr(
            key_light_shapes[0] + ".intensity",
            light_intensity
        )

    cmds.xform(
        key_light_transform,
        translation=(-5, 5, 6)
    )

    if cmds.objExists("fillLight"):
        fill_light_transform = "fillLight"
    else:
        fill_light = cmds.pointLight(
            name="fillLight",
            intensity=light_intensity * 0.8
        )

        fill_light_transform = cmds.listRelatives(
            fill_light,
            parent=True
        )[0]

    fill_light_shapes = cmds.listRelatives(
        fill_light_transform,
        shapes=True
    )

    if fill_light_shapes:
        cmds.setAttr(
            fill_light_shapes[0] + ".intensity",
            light_intensity * 0.8
        )

    cmds.xform(
        fill_light_transform,
        translation=(5, 5, 6)
    )

    if cmds.objExists("backLight"):
        back_light_transform = "backLight"
    else:
        back_light = cmds.pointLight(
            name="backLight",
            intensity=light_intensity * 0.4
        )

        back_light_transform = cmds.listRelatives(
            back_light,
            parent=True
        )[0]

    back_light_shapes = cmds.listRelatives(
        back_light_transform,
        shapes=True
    )

    if back_light_shapes:
        cmds.setAttr(
            back_light_shapes[0] + ".intensity",
            light_intensity * 0.4
        )

    cmds.xform(
        back_light_transform,
        translation=(0, 4, -7)
    )


def create_ground_plane():

    if cmds.objExists("groundPlane"):
        cmds.setAttr("groundPlane.visibility", True)
        return

    ground_plane = cmds.polyPlane(
        width=20,
        height=20,
        name="groundPlane"
    )

    cmds.move(0, 0, 0, ground_plane[0])

    return ground_plane


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


class TurntableGeneratorGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__(parent=get_main_maya_win())
        self.setWindowTitle("3D Model Turntable Generator")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)

        self.original_background_color = cmds.displayRGBColor(
            "background",
            query=True
        )

        self.create_layout()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()

        self.rotation_duration_label = QtWidgets.QLabel(
            "Rotation Duration (seconds):"
        )
        self.main_lay.addWidget(self.rotation_duration_label)

        self.rotation_duration_input = QtWidgets.QSpinBox()
        self.rotation_duration_input.setRange(1, 60)
        self.rotation_duration_input.setValue(5)
        self.main_lay.addWidget(self.rotation_duration_input)

        self.camera_distance_label = QtWidgets.QLabel(
            "Camera Distance:"
        )
        self.main_lay.addWidget(self.camera_distance_label)

        self.camera_distance_input = QtWidgets.QSpinBox()
        self.camera_distance_input.setRange(1, 50)
        self.camera_distance_input.setValue(10)
        self.main_lay.addWidget(self.camera_distance_input)

        self.camera_angle_label = QtWidgets.QLabel(
            "Camera Angle:"
        )
        self.main_lay.addWidget(self.camera_angle_label)

        self.camera_angle_input = QtWidgets.QSpinBox()
        self.camera_angle_input.setRange(0, 90)
        self.camera_angle_input.setValue(30)
        self.main_lay.addWidget(self.camera_angle_input)

        self.light_intensity_label = QtWidgets.QLabel(
            "Light Intensity: 5"
        )
        self.main_lay.addWidget(self.light_intensity_label)

        self.light_intensity_slider = QtWidgets.QSlider(
            QtCore.Qt.Orientation.Horizontal
        )
        self.light_intensity_slider.setRange(1, 10)
        self.light_intensity_slider.setValue(5)
        self.main_lay.addWidget(self.light_intensity_slider)

        self.key_light_checkbox = QtWidgets.QCheckBox(
            "Key Light"
        )
        self.key_light_checkbox.setChecked(True)
        self.main_lay.addWidget(self.key_light_checkbox)

        self.fill_light_checkbox = QtWidgets.QCheckBox(
            "Fill Light"
        )
        self.fill_light_checkbox.setChecked(True)
        self.main_lay.addWidget(self.fill_light_checkbox)

        self.back_light_checkbox = QtWidgets.QCheckBox(
            "Back Light"
        )
        self.back_light_checkbox.setChecked(True)
        self.main_lay.addWidget(self.back_light_checkbox)

        self.background_color_btn = QtWidgets.QPushButton(
            "Change Background Color"
        )
        self.main_lay.addWidget(self.background_color_btn)

        self.reset_background_btn = QtWidgets.QPushButton(
            "Reset Background"
        )
        self.main_lay.addWidget(self.reset_background_btn)

        self.ground_plane_checkbox = QtWidgets.QCheckBox(
            "Enable Ground Plane"
        )

        if cmds.objExists("groundPlane"):
            ground_plane_visible = cmds.getAttr(
                "groundPlane.visibility"
            )
            self.ground_plane_checkbox.setChecked(
                ground_plane_visible
            )

        self.main_lay.addWidget(self.ground_plane_checkbox)

        self.create_turntable_btn = QtWidgets.QPushButton(
            "Create Turntable"
        )
        self.main_lay.addWidget(self.create_turntable_btn)

        self.create_camera_btn = QtWidgets.QPushButton(
            "Create Camera"
        )
        self.main_lay.addWidget(self.create_camera_btn)

        self.setup_lighting_btn = QtWidgets.QPushButton(
            "Setup Lighting"
        )
        self.main_lay.addWidget(self.setup_lighting_btn)

        self.preview_animation_btn = QtWidgets.QPushButton(
            "Preview Animation"
        )
        self.main_lay.addWidget(self.preview_animation_btn)

        self.reset_settings_btn = QtWidgets.QPushButton(
            "Reset Settings"
        )
        self.main_lay.addWidget(self.reset_settings_btn)

        self.create_turntable_btn.clicked.connect(self.create_turntable)

        self.create_camera_btn.clicked.connect(
            self.create_camera_from_settings
        )

        self.setup_lighting_btn.clicked.connect(
            self.setup_lighting_from_settings
        )

        self.preview_animation_btn.clicked.connect(
            self.preview_animation
        )

        self.reset_settings_btn.clicked.connect(
            self.reset_settings
        )

        self.light_intensity_slider.valueChanged.connect(
            self.update_light_intensity
        )

        self.key_light_checkbox.toggled.connect(
            lambda enabled: self.toggle_light("keyLight", enabled)
        )

        self.fill_light_checkbox.toggled.connect(
            lambda enabled: self.toggle_light("fillLight", enabled)
        )

        self.back_light_checkbox.toggled.connect(
            lambda enabled: self.toggle_light("backLight", enabled)
        )

        self.background_color_btn.clicked.connect(
            self.change_background_color
        )

        self.reset_background_btn.clicked.connect(
            self.reset_background_color
        )

        self.ground_plane_checkbox.toggled.connect(
            self.toggle_ground_plane
        )

        self.setLayout(self.main_lay)

    def create_turntable(self):

        model_group = group_selected_3d_models()

        if not model_group:
            return

        create_turntable_platform()

        turntable_group = create_turntable_group()

        if not turntable_group:
            return

        rotation_duration = self.rotation_duration_input.value()

        create_rotation_animation(rotation_duration)

    def create_camera_from_settings(self):

        camera_distance = self.camera_distance_input.value()
        camera_angle = self.camera_angle_input.value()

        create_camera(camera_distance, camera_angle)

    def setup_lighting_from_settings(self):

        light_intensity = self.light_intensity_slider.value()

        create_three_point_lighting(light_intensity)

        self.toggle_light(
            "keyLight",
            self.key_light_checkbox.isChecked()
        )

        self.toggle_light(
            "fillLight",
            self.fill_light_checkbox.isChecked()
        )

        self.toggle_light(
            "backLight",
            self.back_light_checkbox.isChecked()
        )

    def preview_animation(self):

        if not cmds.objExists("turntable_GRP"):
            cmds.warning("Please create the turntable first.")
            return

        cmds.currentTime(1)
        cmds.play(forward=True)

    def reset_settings(self):

        self.rotation_duration_input.setValue(5)

        self.camera_distance_input.setValue(10)

        self.camera_angle_input.setValue(30)

        self.light_intensity_slider.setValue(5)

        self.key_light_checkbox.setChecked(True)

        self.fill_light_checkbox.setChecked(True)

        self.back_light_checkbox.setChecked(True)

        self.ground_plane_checkbox.setChecked(False)

    def update_light_intensity(self, light_intensity):

        self.light_intensity_label.setText(
            "Light Intensity: " + str(light_intensity)
        )

        lights = {
            "keyLight": 1.0,
            "fillLight": 0.8,
            "backLight": 0.4
        }

        for light, intensity_factor in lights.items():
            if cmds.objExists(light):
                light_shapes = cmds.listRelatives(
                    light,
                    shapes=True
                )

                if light_shapes:
                    cmds.setAttr(
                        light_shapes[0] + ".intensity",
                        light_intensity * intensity_factor
                    )

    def toggle_light(self, light_name, enabled):

        if cmds.objExists(light_name):
            light_shapes = cmds.listRelatives(
                light_name,
                shapes=True
            )

            if light_shapes:
                cmds.setAttr(
                    light_shapes[0] + ".visibility",
                    enabled
                )

    def change_background_color(self):

        selected_color = QtWidgets.QColorDialog.getColor(
            parent=self
        )

        if selected_color.isValid():
            red = selected_color.redF()
            green = selected_color.greenF()
            blue = selected_color.blueF()

            cmds.displayRGBColor(
                "background",
                red,
                green,
                blue
            )

    def reset_background_color(self):

        cmds.displayRGBColor(
            "background",
            self.original_background_color[0],
            self.original_background_color[1],
            self.original_background_color[2]
        )

    def toggle_ground_plane(self, enabled):

        if enabled:
            create_ground_plane()

        elif cmds.objExists("groundPlane"):
            cmds.setAttr("groundPlane.visibility", False)
