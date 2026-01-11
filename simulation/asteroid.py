import random
import math
from OpenGL.GL import *
from .utils import draw_sphere, set_material

class Asteroid:
    def __init__(self):
        self.pos = [
            random.uniform(-300, 300),
            random.uniform(550, 1000),  # In space region
            random.uniform(-300, 300)
        ]
        self.radius = random.uniform(5, 18)
        self.rotation_axis = [random.random(), random.random(), random.random()]
        self.rotation_speed = random.uniform(10, 40)
        self.angle = random.random() * 360
        
        # Irregular deformation for rocky look
        self.deform_x = random.uniform(0.6, 1.5)
        self.deform_y = random.uniform(0.5, 1.4)
        self.deform_z = random.uniform(0.7, 1.6)
        
        # Rocky color variation
        self.color_base = random.uniform(0.3, 0.6)
        self.color_var = random.uniform(-0.1, 0.1)
        
        # Slow drift
        self.drift = [
            random.uniform(-2, 2),
            random.uniform(-1, 1),
            random.uniform(-2, 2)
        ]
    
    def update(self, dt):
        self.angle += self.rotation_speed * dt
        # Gentle drift
        self.pos[0] += self.drift[0] * dt
        self.pos[1] += self.drift[1] * dt
        self.pos[2] += self.drift[2] * dt

    def draw(self):
        glPushMatrix()
        glTranslatef(*self.pos)
        glRotatef(self.angle, *self.rotation_axis)
        
        # Rocky asteroid material - grey/brown with variation
        base = self.color_base
        r = base + self.color_var + 0.05
        g = base + self.color_var
        b = base + self.color_var - 0.05
        set_material([r*0.3, g*0.3, b*0.3, 1.0], 
                     [r*0.5, g*0.5, b*0.5, 1.0], 
                     [0.1, 0.1, 0.1, 1.0], 8.0)
        
        # Irregular deformed sphere for rocky shape
        glScalef(self.deform_x, self.deform_y, self.deform_z)
        draw_sphere(self.radius, 10, 10)  # Low poly for faceted rocky look
        
        # Add crater bumps (smaller spheres on surface)
        glDisable(GL_LIGHTING)
        glColor3f(r*0.2, g*0.2, b*0.2)  # Darker craters
        
        # Draw 2-3 crater indentations
        num_craters = random.randint(2, 4)
        for i in range(num_craters):
            glPushMatrix()
            crater_angle = i * (360 / num_craters)
            glRotatef(crater_angle, 0, 1, 0)
            glTranslatef(self.radius * 0.8, 0, 0)
            draw_sphere(self.radius * 0.2, 6, 6)
            glPopMatrix()
        
        glEnable(GL_LIGHTING)
        glPopMatrix()

class AsteroidField:
    def __init__(self, count=40):
        self.asteroids = [Asteroid() for _ in range(count)]
        self.collision_cooldown = 0.0  # Prevent spam

    def reset(self):
        self.asteroids = [Asteroid() for _ in range(len(self.asteroids))]
        self.collision_cooldown = 0.0

    def update(self, dt):
        for a in self.asteroids:
            a.update(dt)
        # Decrease collision cooldown
        if self.collision_cooldown > 0:
            self.collision_cooldown -= dt

    def draw(self):
        for a in self.asteroids:
            a.draw()
    
    def get_closest_distance(self, capsule_pos):
        """Get distance to closest asteroid for proximity warning"""
        min_dist = float('inf')
        for a in self.asteroids:
            dist = math.sqrt(
                (a.pos[0] - capsule_pos[0])**2 + 
                (a.pos[1] - capsule_pos[1])**2 + 
                (a.pos[2] - capsule_pos[2])**2
            )
            actual_dist = dist - a.radius
            if actual_dist < min_dist:
                min_dist = actual_dist
        return min_dist
            
    def check_collision(self, capsule_pos, capsule_radius):
        # Cooldown prevents multiple hits from same asteroid
        if self.collision_cooldown > 0:
            return False
            
        for a in self.asteroids:
            # Simple sphere collision
            dist_sq = (a.pos[0] - capsule_pos[0])**2 + \
                      (a.pos[1] - capsule_pos[1])**2 + \
                      (a.pos[2] - capsule_pos[2])**2
            min_dist = a.radius + capsule_radius
            if dist_sq < min_dist * min_dist:
                self.collision_cooldown = 1.0  # 1 second cooldown
                # Move asteroid away after collision
                a.pos[0] += random.uniform(-50, 50)
                a.pos[1] += random.uniform(20, 50)
                a.pos[2] += random.uniform(-50, 50)
                return True
        return False
