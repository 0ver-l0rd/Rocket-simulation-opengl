import random
from OpenGL.GL import *
from .utils import draw_cylinder, draw_sphere, set_material

def draw_launch_pad():
    """Draw a realistic SpaceX-style launch pad with tower and structures"""
    import math
    glPushMatrix()
    
    # === MAIN CONCRETE PAD ===
    set_material([0.55, 0.53, 0.5, 1.0], [0.65, 0.63, 0.6, 1.0], [0.3, 0.3, 0.3, 1.0], 10.0)
    glPushMatrix()
    glTranslatef(0, -2.5, 0)
    glScalef(25, 1.0, 25)
    draw_cube()
    glPopMatrix()
    
    # === TALL LAUNCH TOWER (SpaceX Starship style) ===
    # Main tower structure - dark grey steel
    set_material([0.25, 0.27, 0.3, 1.0], [0.35, 0.37, 0.4, 1.0], [0.5, 0.5, 0.55, 1.0], 40.0)
    glPushMatrix()
    glTranslatef(-15, 0, 0)
    glRotatef(-90, 1, 0, 0)
    draw_cylinder(2.5, 2.0, 80, 12, 10)  # Tall main tower
    glPopMatrix()
    
    # Tower horizontal beams (lattice structure)
    for height in range(10, 80, 10):
        glPushMatrix()
        glTranslatef(-15, height, 0)
        # Horizontal beam toward rocket
        set_material([0.3, 0.32, 0.35, 1.0], [0.4, 0.42, 0.45, 1.0], [0.5, 0.5, 0.55, 1.0], 30.0)
        glPushMatrix()
        glRotatef(90, 0, 1, 0)
        glRotatef(-90, 1, 0, 0)
        draw_cylinder(0.4, 0.4, 12, 8, 1)
        glPopMatrix()
        glPopMatrix()
    
    # Service arm (at rocket level)
    set_material([0.4, 0.42, 0.45, 1.0], [0.5, 0.52, 0.55, 1.0], [0.6, 0.6, 0.65, 1.0], 35.0)
    glPushMatrix()
    glTranslatef(-10, 25, 0)
    glScalef(8, 3, 4)
    draw_cube()
    glPopMatrix()
    
    # === SECONDARY STRUCTURES ===
    # Small support building next to tower
    set_material([0.5, 0.5, 0.52, 1.0], [0.6, 0.6, 0.62, 1.0], [0.4, 0.4, 0.4, 1.0], 20.0)
    glPushMatrix()
    glTranslatef(-25, 2, -15)
    glScalef(8, 8, 10)
    draw_cube()
    glPopMatrix()
    
    # Fuel storage tanks (cylindrical)
    set_material([0.7, 0.72, 0.75, 1.0], [0.8, 0.82, 0.85, 1.0], [0.9, 0.9, 0.9, 1.0], 60.0)
    glPushMatrix()
    glTranslatef(25, 0, -10)
    glRotatef(-90, 1, 0, 0)
    draw_cylinder(4, 4, 12, 16, 4)
    # Tank dome top
    glTranslatef(0, 0, 12)
    draw_cylinder(4, 0, 3, 16, 4)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(25, 0, 8)
    glRotatef(-90, 1, 0, 0)
    draw_cylinder(3.5, 3.5, 10, 16, 4)
    glTranslatef(0, 0, 10)
    draw_cylinder(3.5, 0, 2.5, 16, 4)
    glPopMatrix()
    
    # === FLAME TRENCH / DEFLECTOR ===
    set_material([0.2, 0.2, 0.22, 1.0], [0.3, 0.3, 0.32, 1.0], [0.15, 0.15, 0.15, 1.0], 5.0)
    glPushMatrix()
    glTranslatef(0, -3, 0)
    glScalef(10, 1.5, 10)
    draw_cube()
    glPopMatrix()
    
    # === ACCESS ROAD ===
    set_material([0.25, 0.25, 0.27, 1.0], [0.35, 0.35, 0.37, 1.0], [0.2, 0.2, 0.2, 1.0], 8.0)
    glBegin(GL_QUADS)
    glNormal3f(0, 1, 0)
    # Road leading away from pad
    glVertex3f(-8, -2.4, 25)
    glVertex3f(8, -2.4, 25)
    glVertex3f(8, -2.4, 300)
    glVertex3f(-8, -2.4, 300)
    glEnd()
    
    # Road center line (white/yellow)
    set_material([0.9, 0.85, 0.3, 1.0], [1.0, 0.95, 0.4, 1.0], [0.8, 0.8, 0.6, 1.0], 20.0)
    glBegin(GL_QUADS)
    glNormal3f(0, 1, 0)
    glVertex3f(-0.3, -2.35, 30)
    glVertex3f(0.3, -2.35, 30)
    glVertex3f(0.3, -2.35, 300)
    glVertex3f(-0.3, -2.35, 300)
    glEnd()
    
    # === CONCRETE BARRIERS ===
    set_material([0.6, 0.58, 0.55, 1.0], [0.7, 0.68, 0.65, 1.0], [0.4, 0.4, 0.4, 1.0], 15.0)
    for z in range(30, 200, 40):
        for x_offset in [-12, 12]:
            glPushMatrix()
            glTranslatef(x_offset, -1.5, z)
            glScalef(2, 2, 3)
            draw_cube()
            glPopMatrix()
    
    glPopMatrix()

def draw_mountains():
    """Draw realistic mountain range in background"""
    import math
    
    # Mountain range behind the launch site - grounded properly
    mountains = [
        # (x, z, base_width, height)
        (-350, -350, 150, 100),
        (-180, -400, 180, 150),
        (0, -450, 200, 180),
        (150, -380, 160, 130),
        (300, -350, 140, 110),
        (-450, -320, 130, 90),
        (400, -400, 150, 120),
        # Add more mountains for depth
        (-250, -500, 200, 140),
        (80, -550, 220, 170),
        (250, -480, 180, 130),
    ]
    
    for mx, mz, width, height in mountains:
        glPushMatrix()
        # Position at ground level (-3) - base of cone starts here
        glTranslatef(mx, -3, mz)
        
        # Mountain as cone pointing upward
        glRotatef(-90, 1, 0, 0)  # Rotate so cone points up (Y axis)
        
        # Brownish-grey mountain color with slight variation
        color_var = abs(mx % 60) / 300.0
        set_material([0.42 + color_var, 0.40 + color_var, 0.35, 1.0], 
                     [0.52 + color_var, 0.50 + color_var, 0.45, 1.0], 
                     [0.2, 0.2, 0.2, 1.0], 5.0)
        
        # Draw mountain cone - base radius at bottom, 0 at peak
        draw_cylinder(width/2, 0, height, 12, 6)
        
        glPopMatrix()
    
    # Snow caps on taller mountains
    set_material([0.95, 0.95, 0.97, 1.0], [1.0, 1.0, 1.0, 1.0], [1.0, 1.0, 1.0, 1.0], 80.0)
    for mx, mz, width, height in mountains:
        if height > 130:
            glPushMatrix()
            # Position snow cap at 70% up the mountain
            glTranslatef(mx, -3 + height * 0.7, mz)
            glRotatef(-90, 1, 0, 0)
            # Smaller cone for snow cap
            draw_cylinder(width * 0.2, 0, height * 0.32, 12, 4)
            glPopMatrix()

def draw_grass_field():
    """Draw realistic grass field around launch pad"""
    glPushMatrix()
    glTranslatef(0, -3, 0)
    
    # Realistic grass - darker, more natural green
    set_material([0.15, 0.35, 0.1, 1.0], [0.25, 0.5, 0.15, 1.0], [0.05, 0.1, 0.05, 1.0], 2.0)
    
    # Simple large grass plane (no random flickering)
    glBegin(GL_QUADS)
    glNormal3f(0, 1, 0)
    glColor3f(0.25, 0.5, 0.15)  # Natural grass green
    glVertex3f(-550, 0, -550)
    glVertex3f(550, 0, -550)
    glVertex3f(550, 0, 550)
    glVertex3f(-550, 0, 550)
    glEnd()
    
    # Darker grass sections (static pattern)
    glColor3f(0.2, 0.42, 0.12)
    glBegin(GL_QUADS)
    # Create a few darker patches
    patches = [
        (-200, -300, 100, 120),
        (150, 180, 80, 100),
        (-100, 250, 90, 110),
        (300, -200, 110, 130),
    ]
    for px, pz, w, h in patches:
        glVertex3f(px, 0.01, pz)
        glVertex3f(px + w, 0.01, pz)
        glVertex3f(px + w, 0.01, pz + h)
        glVertex3f(px, 0.01, pz + h)
    glEnd()
    
    # Dirt ring around the pad (brown)
    set_material([0.35, 0.25, 0.15, 1.0], [0.45, 0.35, 0.2, 1.0], [0.1, 0.1, 0.1, 1.0], 3.0)
    glBegin(GL_TRIANGLE_FAN)
    glNormal3f(0, 1, 0)
    glColor3f(0.45, 0.35, 0.2)
    glVertex3f(0, 0.02, 0)  # Center
    import math
    for i in range(37):  # 36 segments + 1 to close
        angle = i * 10
        x = 25 * math.cos(math.radians(angle))
        z = 25 * math.sin(math.radians(angle))
        glVertex3f(x, 0.02, z)
    glEnd()
    
    glPopMatrix()

def draw_building(width, height, depth, color):
    """Draw a realistic building with windows"""
    # Main building body
    set_material(color, color, [0.2, 0.2, 0.2, 1.0], 10.0)
    glPushMatrix()
    glScalef(width, height, depth)
    draw_cube()
    glPopMatrix()
    
    # Add windows (dark blue)
    window_color = [0.1, 0.15, 0.3, 1.0]
    set_material(window_color, window_color, [0.3, 0.3, 0.4, 1.0], 20.0)
    
    # Windows on front face
    window_rows = max(2, int(height / 4))
    window_cols = max(2, int(width / 4))
    
    window_w = (width * 0.7) / window_cols
    window_h = (height * 0.8) / window_rows
    
    for row in range(window_rows):
        for col in range(window_cols):
            glPushMatrix()
            # Position on front face
            x_pos = -width * 0.35 + col * (width * 0.7 / (window_cols - 1 if window_cols > 1 else 1))
            y_pos = -height * 0.4 + row * (height * 0.8 / (window_rows - 1 if window_rows > 1 else 1))
            z_pos = depth / 2 + 0.1
            
            glTranslatef(x_pos, y_pos, z_pos)
            glScalef(window_w * 0.6, window_h * 0.6, 0.1)
            draw_cube()
            glPopMatrix()
    
    # Door on ground level (brown)
    set_material([0.3, 0.2, 0.1, 1.0], [0.4, 0.3, 0.2, 1.0], [0.1, 0.1, 0.1, 1.0], 5.0)
    glPushMatrix()
    glTranslatef(0, -height * 0.4, depth / 2 + 0.1)
    glScalef(width * 0.15, height * 0.25, 0.1)
    draw_cube()
    glPopMatrix()

def draw_cube():
    """Draw a unit cube centered at origin"""
    glBegin(GL_QUADS)
    
    # Front
    glNormal3f(0, 0, 1)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(-0.5, 0.5, 0.5)
    
    # Back
    glNormal3f(0, 0, -1)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(-0.5, 0.5, -0.5)
    glVertex3f(0.5, 0.5, -0.5)
    glVertex3f(0.5, -0.5, -0.5)
    
    # Left
    glNormal3f(-1, 0, 0)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(-0.5, 0.5, 0.5)
    glVertex3f(-0.5, 0.5, -0.5)
    
    # Right
    glNormal3f(1, 0, 0)
    glVertex3f(0.5, -0.5, -0.5)
    glVertex3f(0.5, 0.5, -0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)
    
    # Top
    glNormal3f(0, 1, 0)
    glVertex3f(-0.5, 0.5, -0.5)
    glVertex3f(-0.5, 0.5, 0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(0.5, 0.5, -0.5)
    
    # Bottom
    glNormal3f(0, -1, 0)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(0.5, -0.5, -0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(-0.5, -0.5, 0.5)
    
    glEnd()

def draw_environment():
    """Draw buildings and structures around the launch site"""
    # Main buildings (control centers, hangars, etc)
    buildings = [
        # (x, y, z, width, height, depth, color)
        (-80, 7, -60, 15, 14, 20, [0.7, 0.7, 0.75, 1.0]),  # Grey building
        (-50, 10, -80, 20, 20, 15, [0.6, 0.65, 0.7, 1.0]),  # Control tower
        (70, 5, -50, 12, 10, 18, [0.75, 0.75, 0.8, 1.0]),   # Assembly building
        (60, 8, 40, 16, 16, 12, [0.65, 0.7, 0.75, 1.0]),    # Storage
        (-90, 4, 30, 10, 8, 10, [0.7, 0.6, 0.5, 1.0]),      # Tan building
        (40, 6, -90, 14, 12, 14, [0.68, 0.72, 0.76, 1.0]),  # Office building
        (-110, 5, -30, 12, 10, 16, [0.72, 0.68, 0.65, 1.0]), # Industrial building
        (90, 4, 20, 11, 8, 11, [0.75, 0.7, 0.68, 1.0]),      # Warehouse
    ]
    
    for x, y, z, w, h, d, color in buildings:
        glPushMatrix()
        glTranslatef(x, y - 3, z)
        draw_building(w, h, d, color)
        glPopMatrix()
    
    # Residential houses (smaller with peaked roofs)
    houses = [
        # (x, z, size, color)
        (-150, -100, 6, [0.85, 0.75, 0.65, 1.0]),  # Beige house
        (-140, -120, 5, [0.75, 0.7, 0.65, 1.0]),   # Light brown house
        (-130, -95, 6, [0.8, 0.8, 0.75, 1.0]),     # White house
        (-165, -110, 5, [0.7, 0.75, 0.7, 1.0]),    # Green-grey house
        (120, 80, 6, [0.8, 0.7, 0.6, 1.0]),        # Tan house
        (135, 90, 5, [0.75, 0.75, 0.8, 1.0]),      # Grey house
        (145, 75, 6, [0.85, 0.8, 0.7, 1.0]),       # Cream house
        (110, 95, 5, [0.7, 0.65, 0.6, 1.0]),       # Brown house
        (-145, 110, 6, [0.82, 0.78, 0.72, 1.0]),   # Light grey house
        (-160, 95, 5, [0.75, 0.8, 0.75, 1.0]),     # Pale green house
        (125, -130, 6, [0.8, 0.75, 0.7, 1.0]),     # Beige house back
        (140, -115, 5, [0.85, 0.82, 0.78, 1.0]),   # White house back
    ]
    
    for x, z, size, color in houses:
        draw_house(x, z, size, color)

def draw_house(x, z, size, color):
    """Draw a house with peaked roof"""
    glPushMatrix()
    glTranslatef(x, -3, z)
    
    # Main house body
    set_material(color, color, [0.2, 0.2, 0.2, 1.0], 10.0)
    glPushMatrix()
    glTranslatef(0, size * 0.4, 0)
    glScalef(size, size * 0.8, size)
    draw_cube()
    glPopMatrix()
    
    # Peaked roof (dark grey/brown)
    roof_color = [0.3, 0.25, 0.2, 1.0]
    set_material(roof_color, roof_color, [0.1, 0.1, 0.1, 1.0], 5.0)
    
    # Draw peaked roof as triangular prism
    glPushMatrix()
    glTranslatef(0, size * 0.8, 0)
    
    # Front triangle
    glBegin(GL_TRIANGLES)
    glNormal3f(0, 0, 1)
    glVertex3f(-size * 0.5, 0, size * 0.5)
    glVertex3f(size * 0.5, 0, size * 0.5)
    glVertex3f(0, size * 0.5, size * 0.5)
    glEnd()
    
    # Back triangle
    glBegin(GL_TRIANGLES)
    glNormal3f(0, 0, -1)
    glVertex3f(-size * 0.5, 0, -size * 0.5)
    glVertex3f(0, size * 0.5, -size * 0.5)
    glVertex3f(size * 0.5, 0, -size * 0.5)
    glEnd()
    
    # Left slope
    glBegin(GL_QUADS)
    glNormal3f(-0.7, 0.7, 0)
    glVertex3f(-size * 0.5, 0, -size * 0.5)
    glVertex3f(-size * 0.5, 0, size * 0.5)
    glVertex3f(0, size * 0.5, size * 0.5)
    glVertex3f(0, size * 0.5, -size * 0.5)
    glEnd()
    
    # Right slope
    glBegin(GL_QUADS)
    glNormal3f(0.7, 0.7, 0)
    glVertex3f(size * 0.5, 0, -size * 0.5)
    glVertex3f(0, size * 0.5, -size * 0.5)
    glVertex3f(0, size * 0.5, size * 0.5)
    glVertex3f(size * 0.5, 0, size * 0.5)
    glEnd()
    
    glPopMatrix()
    
    # Small windows
    window_color = [0.15, 0.2, 0.35, 1.0]
    set_material(window_color, window_color, [0.3, 0.3, 0.4, 1.0], 20.0)
    
    # Two windows
    for offset in [-size * 0.2, size * 0.2]:
        glPushMatrix()
        glTranslatef(offset, size * 0.5, size * 0.51)
        glScalef(size * 0.15, size * 0.15, 0.1)
        draw_cube()
        glPopMatrix()
    
    # Door
    set_material([0.25, 0.15, 0.1, 1.0], [0.35, 0.25, 0.15, 1.0], [0.1, 0.1, 0.1, 1.0], 5.0)
    glPushMatrix()
    glTranslatef(0, size * 0.25, size * 0.51)
    glScalef(size * 0.12, size * 0.25, 0.1)
    draw_cube()
    glPopMatrix()
    
    glPopMatrix()

def draw_distant_planet(pos, radius, color):
    """Draw a distant planet"""
    glPushMatrix()
    glTranslatef(*pos)
    set_material(color, color, [0.1, 0.1, 0.1, 1.0], 5.0)
    draw_sphere(radius, 20, 20)
    glPopMatrix()
