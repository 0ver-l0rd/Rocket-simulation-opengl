import math
from OpenGL.GL import *
from .utils import draw_cylinder, draw_disk, draw_sphere, set_material

class Capsule:
    def __init__(self):
        self.pos = [0.0, 0.0, 0.0]
        self.velocity = [0.0, 0.0, 0.0]
        self.rotation = [0.0, 0.0, 0.0] # Pitch, Yaw, Roll
        self.active = False
        self.radius = 3.5  # Match stage 2 radius
        # Health system - 5 bars
        self.max_health = 5
        self.health = 5
        self.destroyed = False
        self.explosion_timer = 0.0
    
    def reset(self):
        self.pos = [0.0, 0.0, 0.0]
        self.velocity = [0.0, 0.0, 0.0]
        self.rotation = [0.0, 0.0, 0.0]
        self.active = False
        self.health = 5
        self.destroyed = False
        self.explosion_timer = 0.0

    def take_damage(self):
        """Take 1 point of damage. Returns True if destroyed."""
        if self.destroyed:
            return True
        self.health -= 1
        if self.health <= 0:
            self.destroyed = True
            self.explosion_timer = 2.0  # 2 second explosion
            return True
        return False

    def update(self, dt):
        if not self.active:
            return
        
        # Handle explosion countdown
        if self.destroyed:
            self.explosion_timer -= dt
            return  # No physics when destroyed
        
        # Simple physics integration - NO GRAVITY in space
        self.pos[0] += self.velocity[0] * dt
        self.pos[1] += self.velocity[1] * dt
        self.pos[2] += self.velocity[2] * dt
        
        # Very gentle drag for realism (space has minimal resistance)
        self.velocity[0] *= 0.98
        self.velocity[1] *= 0.98
        self.velocity[2] *= 0.98

    def thrust(self, amount):
        if not self.active: return
        # Apply thrust in Y direction (up)
        self.velocity[1] += amount

    def strafe(self, dx, dz):
         if not self.active: return
         # Smoother acceleration
         self.velocity[0] += dx
         self.velocity[2] += dz

    def draw(self):
        # Don't draw if destroyed and explosion finished
        if self.destroyed and self.explosion_timer <= 0:
            return
            
        # Draw capsule as SpaceX Dragon-style spacecraft
        glPushMatrix()
        
        if self.active:
            glTranslatef(*self.pos)
            glRotatef(self.rotation[1], 0, 1, 0)
            glRotatef(self.rotation[0], 1, 0, 0)
        # else: position is handled by Rocket.draw()
        
        glPushMatrix()
        glRotatef(-90, 1, 0, 0)  # Point upward
        
        # === ROUNDED DOME TOP ===
        # White dome cap (half sphere look using tapered cone)
        set_material([0.85, 0.85, 0.87, 1.0], [0.9, 0.9, 0.92, 1.0], [1.0, 1.0, 1.0, 1.0], 80.0)
        glPushMatrix()
        glTranslatef(0, 0, 8.0)
        # Create dome shape with multiple stacked sections
        draw_cylinder(2.0, 0.0, 3.0, 24, 8)  # Rounded top dome
        glPopMatrix()
        
        # === UPPER BODY SECTION ===
        set_material([0.82, 0.82, 0.84, 1.0], [0.88, 0.88, 0.9, 1.0], [0.95, 0.95, 0.95, 1.0], 70.0)
        glPushMatrix()
        glTranslatef(0, 0, 5.0)
        draw_cylinder(2.8, 2.0, 3.0, 24, 5)  # Tapered upper section
        glPopMatrix()
        
        # === WINDOW/HATCH (rectangular panel on front) ===
        set_material([0.15, 0.15, 0.18, 1.0], [0.2, 0.2, 0.25, 1.0], [0.4, 0.4, 0.5, 1.0], 40.0)
        glPushMatrix()
        glTranslatef(0, 2.85, 7.0)  # Position on front face
        glScalef(1.2, 0.1, 1.8)
        draw_cylinder(1.0, 1.0, 1.0, 4, 1)  # Square-ish window shape
        glPopMatrix()
        
        # === MAIN TAPERED BODY ===
        set_material([0.8, 0.8, 0.82, 1.0], [0.85, 0.85, 0.88, 1.0], [0.9, 0.9, 0.95, 1.0], 60.0)
        glPushMatrix()
        draw_cylinder(3.5, 2.8, 5.0, 24, 5)  # Main wide tapered body
        glPopMatrix()
        
        # === HEAT SHIELD BASE ===
        set_material([0.25, 0.25, 0.27, 1.0], [0.35, 0.35, 0.38, 1.0], [0.5, 0.5, 0.55, 1.0], 30.0)
        glPushMatrix()
        glTranslatef(0, 0, -1.5)
        draw_cylinder(3.8, 3.5, 1.5, 24, 2)  # Thicker heat shield section
        glPopMatrix()
        
        # Bottom heat shield cap
        glPushMatrix()
        glTranslatef(0, 0, -1.5)
        set_material([0.2, 0.2, 0.22, 1.0], [0.3, 0.3, 0.32, 1.0], [0.4, 0.4, 0.45, 1.0], 20.0)
        draw_disk(0.0, 3.8, 24, 1)
        glPopMatrix()
        
        # === DETAIL LINES / PANEL SEAMS ===
        # Horizontal seam rings
        set_material([0.5, 0.5, 0.52, 1.0], [0.6, 0.6, 0.62, 1.0], [0.7, 0.7, 0.75, 1.0], 40.0)
        for z_pos in [2.0, 4.0, 6.5]:
            glPushMatrix()
            glTranslatef(0, 0, z_pos)
            # Get approximate radius at this height
            if z_pos < 5.0:
                rad = 3.5 - (z_pos / 5.0) * 0.7
            else:
                rad = 2.8 - ((z_pos - 5.0) / 3.0) * 0.8
            draw_cylinder(rad + 0.05, rad + 0.05, 0.1, 24, 1)  # Thin seam ring
            glPopMatrix()
        
        glPopMatrix()
        glPopMatrix()

class Rocket:
    def __init__(self, capsule, thruster_effect=None):
        self.capsule = capsule
        self.thruster_effect = thruster_effect
        self.reset()
        
    def reset(self):
        self.pos = [0.0, 0.0, 0.0]
        self.velocity = [0.0, 0.0, 0.0]
        self.stage1_detached = False
        self.stage2_detached = False
        self.stage1_offset = [0.0, 0.0, 0.0] # Drift
        self.stage1_velocity = [0.0, 0.0, 0.0]
        self.stage2_offset = [0.0, 0.0, 0.0]
        self.stage2_velocity = [0.0, 0.0, 0.0]
        self.capsule.reset()
        self.launched = False
        self.launch_blast_done = False

    def update(self, dt):
        # Physics for the main rocket body if rising
        if self.launched and not self.capsule.active:
            # Initial launch blast (smoke)
            if not self.launch_blast_done and self.thruster_effect:
                for _ in range(3):  # Big smoke burst
                    self.thruster_effect.emit_smoke([self.pos[0], self.pos[1], self.pos[2]], intensity=2.0)
                self.launch_blast_done = True
            
            self.velocity[1] += 10.0 * dt # Acceleration
            self.pos[1] += self.velocity[1] * dt
            
            # Sync capsule pos
            self.capsule.pos = list(self.pos)
            self.capsule.pos[1] += 20.0 # Offset for where capsule sits
            
            # Emit flames from bottom
            if self.thruster_effect and not self.stage1_detached:
                flame_pos = [self.pos[0] + self.stage1_offset[0], 
                            self.pos[1] + self.stage1_offset[1], 
                            self.pos[2] + self.stage1_offset[2]]
                self.thruster_effect.emit(flame_pos, [0, -1, 0], intensity=2.0)

        # Detached parts physics
        if self.stage1_detached:
            self.stage1_offset[1] -= 5.0 * dt # Fall back
            self.stage1_offset[0] += self.stage1_velocity[0] * dt # Drift
            
        if self.stage2_detached:
            self.stage2_offset[1] -= 3.0 * dt
            self.stage2_offset[0] += self.stage2_velocity[0] * dt

    def launch(self):
        self.launched = True

    def detach_stage1(self):
        if not self.stage1_detached:
            self.stage1_detached = True
            self.stage1_velocity = [2.0, -5.0, 2.0] # Drift out

    def detach_stage2(self):
        if not self.stage2_detached and self.stage1_detached:
            self.stage2_detached = True
            self.stage2_velocity = [-2.0, -3.0, -2.0]

    def activate_capsule(self):
        if self.stage2_detached and not self.capsule.active:
            self.capsule.active = True
            # Set capsule position to current rocket position + offset
            self.capsule.pos = list(self.pos)
            self.capsule.pos[1] += 20.0  # Capsule sits on top
            self.capsule.velocity = list(self.velocity) # Inherit momentum
            self.capsule.velocity[1] += 10.0 # Pop off

    def draw(self):
        glPushMatrix()
        glTranslatef(*self.pos)
        
        # --- Stage 1 (Booster) ---
        # Always draw if not detached or if detached (falling away)
        glPushMatrix()
        if self.stage1_detached:
            glTranslatef(*self.stage1_offset)
            glRotatef(self.stage1_offset[1] * 5.0, 1, 0, 0) # Fall tumble
            
        # Draw Booster
        set_material([0.9, 0.3, 0.1, 1.0], [1.0, 0.4, 0.15, 1.0], [0.8, 0.8, 0.8, 1.0], 30.0) # Bright orange-red
        glRotatef(-90, 1, 0, 0)
        draw_cylinder(4.0, 4.0, 12.0, 20, 5)
        
        # Add distinctive black stripe
        glPushMatrix()
        glTranslatef(0, 0, 6)
        set_material([0.1, 0.1, 0.1, 1.0], [0.15, 0.15, 0.15, 1.0], [0.2, 0.2, 0.2, 1.0], 20.0)
        draw_cylinder(4.1, 4.1, 1.0, 20, 1)
        glPopMatrix()
        
        # Fins
        for i in range(4):
            glPushMatrix()
            glRotatef(90 * i, 0, 0, 1)
            glTranslatef(4.0, 0.0, 0.0)
            glRotatef(-45, 0, 1, 0) # Fin angle
            # Simple fin visualization (flattened cylinder)
            glScalef(1.0, 0.1, 3.0)
            draw_cylinder(0.5, 0.0, 4.0, 4, 1)
            glPopMatrix()
        glPopMatrix()

        # --- Stage 2 (Mid Body) ---
        # Only draw stage 2 body when falling
        if self.stage2_detached:
            glPushMatrix()
            glTranslatef(0.0, 12.0, 0.0) # Sit on top of S1
            glTranslatef(*self.stage2_offset)
            
            set_material([0.9, 0.9, 0.95, 1.0], [1.0, 1.0, 1.0, 1.0], [1.0, 1.0, 1.0, 1.0], 80.0)
            glRotatef(-90, 1, 0, 0)
            draw_cylinder(3.5, 3.5, 8.0, 20, 5)
            
            # Red stripe
            glPushMatrix()
            glTranslatef(0, 0, 4)
            set_material([0.9, 0.1, 0.1, 1.0], [1.0, 0.2, 0.2, 1.0], [0.5, 0.5, 0.5, 1.0], 30.0)
            draw_cylinder(3.6, 3.6, 0.8, 20, 1)
            glPopMatrix()
            
            glPopMatrix()
        elif not self.capsule.active:
            # Stage 2 still attached (not falling yet)
            glPushMatrix()
            glTranslatef(0.0, 12.0, 0.0)
            
            set_material([0.9, 0.9, 0.95, 1.0], [1.0, 1.0, 1.0, 1.0], [1.0, 1.0, 1.0, 1.0], 80.0)
            glRotatef(-90, 1, 0, 0)
            draw_cylinder(3.5, 3.5, 8.0, 20, 5)
            
            # Red stripe
            glPushMatrix()
            glTranslatef(0, 0, 4)
            set_material([0.9, 0.1, 0.1, 1.0], [1.0, 0.2, 0.2, 1.0], [0.5, 0.5, 0.5, 1.0], 30.0)
            draw_cylinder(3.6, 3.6, 0.8, 20, 1)
            glPopMatrix()
            
            glPopMatrix()

        # --- Capsule (Yellow Cone) ---
        if not self.capsule.active:
            # Cone attached to rocket - draw at fixed position on top
            glPushMatrix()
            glTranslatef(0.0, 20.0, 0.0)
            self.capsule.draw()
            glPopMatrix()
            
        glPopMatrix()
        
        # When capsule is ACTIVE, draw it separately in world space (outside rocket transforms)
        if self.capsule.active:
            self.capsule.draw()
