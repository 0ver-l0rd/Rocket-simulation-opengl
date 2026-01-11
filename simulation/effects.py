import random
import math
from OpenGL.GL import *
from .utils import draw_sphere

class Particle:
    def __init__(self, pos, color, lifetime, velocity):
        self.pos = list(pos)
        self.color = list(color)
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.velocity = velocity
        self.size = random.uniform(0.5, 2.0)
    
    def update(self, dt):
        self.lifetime -= dt
        self.pos[0] += self.velocity[0] * dt
        self.pos[1] += self.velocity[1] * dt
        self.pos[2] += self.velocity[2] * dt
        
        # Slow down
        self.velocity[0] *= 0.95
        self.velocity[1] *= 0.95
        self.velocity[2] *= 0.95
        
    def is_alive(self):
        return self.lifetime > 0
    
    def draw(self):
        alpha = self.lifetime / self.max_lifetime
        glPushMatrix()
        glTranslatef(*self.pos)
        
        # Emissive glow
        glDisable(GL_LIGHTING)
        glColor4f(self.color[0], self.color[1], self.color[2], alpha)
        
        # Draw as a small sphere
        draw_sphere(self.size, 6, 6)
        
        glEnable(GL_LIGHTING)
        glPopMatrix()

class ThrusterEffect:
    def __init__(self):
        self.particles = []
        
    def emit(self, pos, direction, intensity=1.0):
        """Emit particles from thruster position"""
        # Direction is typically (0, -1, 0) for downward thrust
        num_particles = int(5 * intensity)
        
        for _ in range(num_particles):
            # Random spread
            spread = 3.0
            vel = [
                direction[0] * random.uniform(10, 30) + random.uniform(-spread, spread),
                direction[1] * random.uniform(10, 30) + random.uniform(-spread, spread),
                direction[2] * random.uniform(10, 30) + random.uniform(-spread, spread)
            ]
            
            # Color: orange to yellow flame
            if random.random() > 0.3:
                color = [1.0, random.uniform(0.5, 0.8), 0.0, 1.0]  # Orange
            else:
                color = [1.0, 1.0, random.uniform(0.0, 0.3), 1.0]  # Yellow-white
            
            particle = Particle(pos, color, random.uniform(0.2, 0.5), vel)
            self.particles.append(particle)
    
    def emit_smoke(self, pos, intensity=1.0):
        """Emit smoke/exhaust particles (grey/white)"""
        num_particles = int(25 * intensity)
        
        for _ in range(num_particles):
            # Spread outward and upward - VERY WIDE
            spread = 40.0  # Much wider spread
            vel = [
                random.uniform(-spread, spread),
                random.uniform(10, 35),  # Upward bias
                random.uniform(-spread, spread)
            ]
            
            # Grey/white smoke colors
            grey = random.uniform(0.5, 0.9)
            color = [grey, grey, grey, 1.0]
            
            particle = Particle(pos, color, random.uniform(1.0, 2.0), vel)
            self.particles.append(particle)
    
    def emit_explosion(self, pos, intensity=1.0):
        """Emit RED explosion particles when destroyed"""
        num_particles = int(30 * intensity)
        
        for _ in range(num_particles):
            # Spread in all directions - explosive
            spread = 60.0
            vel = [
                random.uniform(-spread, spread),
                random.uniform(-spread/2, spread),  # Mostly upward
                random.uniform(-spread, spread)
            ]
            
            # Red/orange explosion colors
            if random.random() > 0.3:
                color = [1.0, random.uniform(0.0, 0.3), 0.0, 1.0]  # Red
            else:
                color = [1.0, random.uniform(0.3, 0.6), 0.0, 1.0]  # Orange-red
            
            particle = Particle(pos, color, random.uniform(0.8, 1.5), vel)
            particle.size = random.uniform(1.5, 4.0)  # Bigger particles
            self.particles.append(particle)
    
    def update(self, dt):
        # Update all particles
        for p in self.particles:
            p.update(dt)
        
        # Remove dead particles
        self.particles = [p for p in self.particles if p.is_alive()]
    
    def draw(self):
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE)  # Additive blending for glow
        glDepthMask(GL_FALSE)  # Don't write to depth buffer
        
        for p in self.particles:
            p.draw()
        
        glDepthMask(GL_TRUE)
        glDisable(GL_BLEND)
    
    def clear(self):
        self.particles = []

class StarField:
    def __init__(self, count=500):
        self.stars = []
        for _ in range(count):
            self.stars.append([
                random.uniform(-2000, 2000),
                random.uniform(500, 2000),  # Above, in "space"
                random.uniform(-2000, 2000),
                random.uniform(0.5, 2.0)  # Size
            ])
    
    def draw(self):
        glDisable(GL_LIGHTING)
        glColor3f(1.0, 1.0, 1.0)
        
        glPointSize(2.0)
        glBegin(GL_POINTS)
        for star in self.stars:
            glVertex3f(star[0], star[1], star[2])
        glEnd()
        
        glEnable(GL_LIGHTING)
