import math
from OpenGL.GL import *
from OpenGL.GLU import *
from .utils import deg2rad

class Camera:
    def __init__(self):
        self.pos = [0.0, 50.0, 150.0]
        # Orbital camera parameters
        self.orbit_angle_h = 0.0    # Horizontal angle (left/right)
        self.orbit_angle_v = 15.0   # Vertical angle (up/down view)
        self.orbit_distance = 60.0  # Distance from target
        self.target = [0.0, 0.0, 0.0]  # What we're looking at
        
        # Legacy parameters for compatibility
        self.yaw = 0.0
        self.pitch = -20.0
        self.speed = 2.0
        self.sensitivity = 0.2

    def reset(self):
        self.pos = [0.0, 50.0, 150.0]
        self.orbit_angle_h = 0.0
        self.orbit_angle_v = 15.0
        self.orbit_distance = 60.0
        self.yaw = 0.0
        self.pitch = -20.0

    def orbit(self, d_horizontal, d_vertical, d_distance):
        """Orbit camera around target with arrow keys"""
        # Rotate horizontally (left/right arrows)
        self.orbit_angle_h += d_horizontal * 2.0
        
        # Rotate vertically (looking up/down)
        self.orbit_angle_v += d_vertical * 1.5
        # Clamp vertical to avoid flipping
        self.orbit_angle_v = max(-60.0, min(80.0, self.orbit_angle_v))
        
        # Zoom in/out (distance from target)
        self.orbit_distance += d_distance * 3.0
        self.orbit_distance = max(20.0, min(200.0, self.orbit_distance))

    def update_orbit_position(self, target_pos):
        """Calculate camera position based on orbit around target"""
        self.target = list(target_pos)
        
        # Convert angles to radians
        h_rad = math.radians(self.orbit_angle_h)
        v_rad = math.radians(self.orbit_angle_v)
        
        # Calculate camera position on sphere around target
        self.pos[0] = self.target[0] + self.orbit_distance * math.sin(h_rad) * math.cos(v_rad)
        self.pos[1] = self.target[1] + self.orbit_distance * math.sin(v_rad) + 10.0
        self.pos[2] = self.target[2] + self.orbit_distance * math.cos(h_rad) * math.cos(v_rad)

    def apply_orbit_view(self):
        """Apply orbital camera view - always looking at target"""
        gluLookAt(self.pos[0], self.pos[1], self.pos[2],
                  self.target[0], self.target[1] + 5.0, self.target[2],
                  0.0, 1.0, 0.0)

    def apply_view(self):
        # Calculate direction vector
        rad_yaw = deg2rad(self.yaw)
        rad_pitch = deg2rad(self.pitch)
        
        front_x = math.sin(rad_yaw) * math.cos(rad_pitch)
        front_y = math.sin(rad_pitch)
        front_z = -math.cos(rad_yaw) * math.cos(rad_pitch)
        
        target = [
            self.pos[0] + front_x,
            self.pos[1] + front_y,
            self.pos[2] + front_z
        ]
        
        gluLookAt(self.pos[0], self.pos[1], self.pos[2],
                  target[0], target[1], target[2],
                  0.0, 1.0, 0.0)

    def move(self, dx, dy, dz):
        # Move relative to camera orientation
        rad_yaw = deg2rad(self.yaw)
        
        # Forward vector (flattened for walking/flying)
        fw_x = math.sin(rad_yaw)
        fw_z = -math.cos(rad_yaw)
        
        # Right vector
        rt_x = math.cos(rad_yaw)
        rt_z = math.sin(rad_yaw)
        
        self.pos[0] += (fw_x * dz) + (rt_x * dx)
        self.pos[1] += dy
        self.pos[2] += (fw_z * dz) + (rt_z * dx)

    def rotate(self, d_yaw, d_pitch):
        self.yaw += d_yaw * self.sensitivity
        self.pitch += d_pitch * self.sensitivity
        
        # Clamp pitch
        if self.pitch > 89.0: self.pitch = 89.0
        if self.pitch < -89.0: self.pitch = -89.0
