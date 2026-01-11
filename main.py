import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math
from simulation.camera import Camera
from simulation.rocket import Rocket, Capsule
from simulation.asteroid import AsteroidField
from simulation.effects import ThrusterEffect, StarField
from simulation.utils import set_material, draw_sphere
from simulation.environment import draw_launch_pad, draw_grass_field, draw_environment, draw_distant_planet, draw_mountains

def draw_health_bar(display, health, max_health):
    """Draw health bar on the left side of the screen with 5 divisions"""
    # Switch to 2D orthographic projection for HUD
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, display[0], 0, display[1], -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    # Disable lighting and depth for HUD
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    
    # Health bar position and size
    bar_x = 30
    bar_y = display[1] - 150  # Top-left area
    bar_width = 25
    bar_height = 100
    segment_height = bar_height / max_health
    
    # Colors for each health level (from bottom to top when drawing)
    # health 5 = green, 4 = yellow, 3 = orange, 2 = light red, 1 = dark red
    health_colors = [
        (0.6, 0.0, 0.0),   # 1 health - dark red
        (0.9, 0.2, 0.2),   # 2 health - light red  
        (1.0, 0.5, 0.0),   # 3 health - orange
        (1.0, 0.85, 0.0),  # 4 health - yellow
        (0.0, 0.8, 0.2),   # 5 health - green (full)
    ]
    
    # Draw background (dark grey)
    glColor3f(0.2, 0.2, 0.2)
    glBegin(GL_QUADS)
    glVertex2f(bar_x - 2, bar_y - 2)
    glVertex2f(bar_x + bar_width + 2, bar_y - 2)
    glVertex2f(bar_x + bar_width + 2, bar_y + bar_height + 2)
    glVertex2f(bar_x - 2, bar_y + bar_height + 2)
    glEnd()
    
    # Draw health segments (filled based on current health)
    for i in range(max_health):
        segment_y = bar_y + i * segment_height
        
        if i < health:
            # Filled segment - color based on CURRENT health level
            color_idx = health - 1  # 0-indexed color for current health
            r, g, b = health_colors[color_idx]
            glColor3f(r, g, b)
        else:
            # Empty segment - dark
            glColor3f(0.1, 0.1, 0.1)
        
        glBegin(GL_QUADS)
        glVertex2f(bar_x, segment_y + 1)
        glVertex2f(bar_x + bar_width, segment_y + 1)
        glVertex2f(bar_x + bar_width, segment_y + segment_height - 1)
        glVertex2f(bar_x, segment_y + segment_height - 1)
        glEnd()
    
    # Draw segment dividers (white lines)
    glColor3f(0.5, 0.5, 0.5)
    for i in range(1, max_health):
        line_y = bar_y + i * segment_height
        glBegin(GL_LINES)
        glVertex2f(bar_x, line_y)
        glVertex2f(bar_x + bar_width, line_y)
        glEnd()
    
    # Draw border
    glColor3f(0.7, 0.7, 0.7)
    glBegin(GL_LINE_LOOP)
    glVertex2f(bar_x - 2, bar_y - 2)
    glVertex2f(bar_x + bar_width + 2, bar_y - 2)
    glVertex2f(bar_x + bar_width + 2, bar_y + bar_height + 2)
    glVertex2f(bar_x - 2, bar_y + bar_height + 2)
    glEnd()
    
    # Restore state
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_proximity_warning(display, proximity):
    """Draw red transparent flash on screen corners when close to objects
    proximity: 0.0 = far, 1.0 = very close/collision
    """
    if proximity <= 0:
        return
    
    # Switch to 2D orthographic projection
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, display[0], 0, display[1], -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    # Enable blending for transparency
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    # Red vignette intensity based on proximity
    alpha = min(0.6, proximity * 0.8)
    
    # Draw corner gradients (red fading to transparent toward center)
    w, h = display
    corner_size = 150  # Size of the red corner effect
    
    # Bottom-left corner
    glBegin(GL_TRIANGLES)
    glColor4f(1.0, 0.0, 0.0, alpha)
    glVertex2f(0, 0)
    glColor4f(1.0, 0.0, 0.0, 0.0)
    glVertex2f(corner_size, 0)
    glVertex2f(0, corner_size)
    glEnd()
    
    # Bottom-right corner
    glBegin(GL_TRIANGLES)
    glColor4f(1.0, 0.0, 0.0, alpha)
    glVertex2f(w, 0)
    glColor4f(1.0, 0.0, 0.0, 0.0)
    glVertex2f(w - corner_size, 0)
    glVertex2f(w, corner_size)
    glEnd()
    
    # Top-left corner
    glBegin(GL_TRIANGLES)
    glColor4f(1.0, 0.0, 0.0, alpha)
    glVertex2f(0, h)
    glColor4f(1.0, 0.0, 0.0, 0.0)
    glVertex2f(corner_size, h)
    glVertex2f(0, h - corner_size)
    glEnd()
    
    # Top-right corner
    glBegin(GL_TRIANGLES)
    glColor4f(1.0, 0.0, 0.0, alpha)
    glVertex2f(w, h)
    glColor4f(1.0, 0.0, 0.0, 0.0)
    glVertex2f(w - corner_size, h)
    glVertex2f(w, h - corner_size)
    glEnd()
    
    # Edge strips for fuller effect
    edge_width = 80
    
    # Left edge
    glBegin(GL_QUADS)
    glColor4f(1.0, 0.0, 0.0, alpha * 0.5)
    glVertex2f(0, corner_size)
    glVertex2f(0, h - corner_size)
    glColor4f(1.0, 0.0, 0.0, 0.0)
    glVertex2f(edge_width, h - corner_size)
    glVertex2f(edge_width, corner_size)
    glEnd()
    
    # Right edge
    glBegin(GL_QUADS)
    glColor4f(1.0, 0.0, 0.0, alpha * 0.5)
    glVertex2f(w, corner_size)
    glVertex2f(w, h - corner_size)
    glColor4f(1.0, 0.0, 0.0, 0.0)
    glVertex2f(w - edge_width, h - corner_size)
    glVertex2f(w - edge_width, corner_size)
    glEnd()
    
    # Restore state
    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def main():
    pygame.init()
    
    # Get screen info for fullscreen
    screen_info = pygame.display.Info()
    display = (screen_info.current_w, screen_info.current_h)
    
    pygame.display.set_caption("Rocket Simulation")
    
    # Start in TRUE FULLSCREEN (covers everything including taskbar)
    # Press F11 for borderless window, F12 for true fullscreen, ESC to exit
    screen = pygame.display.set_mode(display, DOUBLEBUF | OPENGL | pygame.FULLSCREEN)
    fullscreen_mode = 2  # 0=windowed, 1=borderless, 2=true fullscreen

    # OpenGL Setup
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glShadeModel(GL_SMOOTH)

    # Projection Setup
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, (display[0]/display[1]), 0.1, 2000.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Light Position
    light_pos = [100.0, 100.0, 100.0, 1.0]
    glLightfv(GL_LIGHT0, GL_POSITION, light_pos)
    
    # Objects
    camera = Camera()
    capsule = Capsule()
    thruster_effect = ThrusterEffect()
    rocket = Rocket(capsule, thruster_effect)
    asteroids = AsteroidField(30)  # Reduced count for less density
    stars = StarField(800)
    
    clock = pygame.time.Clock()
    
    running = True
    game_state = "PAD" # PAD, LAUNCHED, ORBIT
    
    while running:
        dt = clock.tick(60) / 1000.0 # Delta time in seconds
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                # F11 = Borderless fullscreen (taskbar visible)
                if event.key == pygame.K_F11:
                    pygame.display.set_mode(display, DOUBLEBUF | OPENGL | pygame.NOFRAME)
                    fullscreen_mode = 1
                    # Re-setup OpenGL projection
                    glMatrixMode(GL_PROJECTION)
                    glLoadIdentity()
                    gluPerspective(45, (display[0]/display[1]), 0.1, 2000.0)
                    glMatrixMode(GL_MODELVIEW)
                # F12 = True fullscreen (covers EVERYTHING)
                if event.key == pygame.K_F12:
                    pygame.display.set_mode(display, DOUBLEBUF | OPENGL | pygame.FULLSCREEN)
                    fullscreen_mode = 2
                    # Re-setup OpenGL projection
                    glMatrixMode(GL_PROJECTION)
                    glLoadIdentity()
                    gluPerspective(45, (display[0]/display[1]), 0.1, 2000.0)
                    glMatrixMode(GL_MODELVIEW)
                if event.key == pygame.K_SPACE:
                    if game_state == "PAD":
                        rocket.launch()
                        game_state = "LAUNCHED"
                if event.key == pygame.K_1:
                    rocket.detach_stage1()
                if event.key == pygame.K_2:
                    # Detach stage 2 AND activate capsule (final separation)
                    rocket.detach_stage2()
                    rocket.activate_capsule()
                    game_state = "ORBIT"
                    # Slow down rocket significantly
                    rocket.velocity[1] *= 0.5
                if event.key == pygame.K_r:
                    rocket.reset()
                    asteroids.reset()
                    game_state = "PAD"
        
        # Continuous Input
        keys = pygame.key.get_pressed()
        
        if capsule.active:
            thrust = 0.0
            dx = 0.0
            dz = 0.0
            
            # SHIFT key speed boost - incremental increase (FAST!)
            base_speed = 50.0
            if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
                # Increase speed multiplier incrementally - goes up to 15x!
                capsule.speed_boost = min(15.0, getattr(capsule, 'speed_boost', 1.0) + 5.0 * dt)
            else:
                # Reset when shift released
                capsule.speed_boost = 1.0
            
            move_speed = base_speed * capsule.speed_boost
            
            if keys[pygame.K_SPACE]: 
                thrust = 40.0 * capsule.speed_boost * dt
                # Down thruster (thrusting up)
                thruster_pos = capsule.pos[:]
                thruster_pos[1] -= 3.0
                thruster_effect.emit(thruster_pos, [0, -1, 0], intensity=0.8 * capsule.speed_boost)
            if keys[pygame.K_w]: 
                dz = -move_speed * dt
                # Back thruster (moving forward)
                thruster_pos = capsule.pos[:]
                thruster_pos[2] += 2.5
                thruster_effect.emit(thruster_pos, [0, 0, 1], intensity=0.5 * capsule.speed_boost)
            if keys[pygame.K_s]: 
                dz = move_speed * dt
                # Front thruster (moving backward)
                thruster_pos = capsule.pos[:]
                thruster_pos[2] -= 2.5
                thruster_effect.emit(thruster_pos, [0, 0, -1], intensity=0.5 * capsule.speed_boost)
            if keys[pygame.K_a]: 
                dx = -move_speed * dt
                # Right thruster (moving left)
                thruster_pos = capsule.pos[:]
                thruster_pos[0] += 2.5
                thruster_effect.emit(thruster_pos, [1, 0, 0], intensity=0.5 * capsule.speed_boost)
            if keys[pygame.K_d]: 
                dx = move_speed * dt
                # Left thruster (moving right)
                thruster_pos = capsule.pos[:]
                thruster_pos[0] -= 2.5
                thruster_effect.emit(thruster_pos, [-1, 0, 0], intensity=0.5 * capsule.speed_boost)
            if keys[pygame.K_z]: 
                # Downward thrust
                capsule.velocity[1] -= 40.0 * capsule.speed_boost * dt
                # Top thruster (moving down)
                thruster_pos = capsule.pos[:]
                thruster_pos[1] += 3.0
                thruster_effect.emit(thruster_pos, [0, 1, 0], intensity=0.8 * capsule.speed_boost)
            
            capsule.thrust(thrust)
            capsule.strafe(dx, dz)
        
        # Arrow key camera controls - orbit around the rocket/capsule
        if keys[pygame.K_LEFT]:
            camera.orbit(-1.0, 0, 0)  # Orbit left
        if keys[pygame.K_RIGHT]:
            camera.orbit(1.0, 0, 0)   # Orbit right
        if keys[pygame.K_UP]:
            camera.orbit(0, 0, -1.0)  # Zoom in / move closer
        if keys[pygame.K_DOWN]:
            camera.orbit(0, 0, 1.0)   # Zoom out / move back for broader view
        
        # Updates
        rocket.update(dt)
        capsule.update(dt)
        asteroids.update(dt)
        thruster_effect.update(dt)
        
        # Capsule thruster effects
        if capsule.active and keys[pygame.K_SPACE]:
            thruster_pos = capsule.pos[:]
            thruster_pos[1] -= 2.0
            thruster_effect.emit(thruster_pos, [0, -1, 0], intensity=1.5)
        
        # Camera Logic - Orbital follow
        target_pos = rocket.pos if not capsule.active else capsule.pos
        altitude = target_pos[1]
        
        # Adjust camera distance based on altitude for better viewing
        if altitude > 400:
            # In space - allow more zoom range
            camera.orbit_distance = max(30.0, min(150.0, camera.orbit_distance))
        elif altitude > 100:
            # Mid altitude - default distance
            camera.orbit_distance = max(40.0, min(120.0, camera.orbit_distance))
        
        # Update orbit camera position based on target
        camera.update_orbit_position(target_pos)
        
        # Collision
        if capsule.active and not capsule.destroyed:
            if asteroids.check_collision(capsule.pos, 3.5):
                # Take damage
                destroyed = capsule.take_damage()
                
                if destroyed:
                    # RED EXPLOSION when destroyed!
                    for _ in range(50):
                        thruster_effect.emit_explosion(capsule.pos, intensity=5.0)
                    print("CAPSULE DESTROYED!")
                else:
                    # Hit effect - smoke
                    for _ in range(20):
                        thruster_effect.emit_smoke(capsule.pos, intensity=3.0)
                    print(f"COLLISION! Health: {capsule.health}/{capsule.max_health}")
                
                # Slow down on hit
                capsule.velocity[0] *= 0.3
                capsule.velocity[1] *= 0.3
                capsule.velocity[2] *= 0.3

        # Render
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        # Camera - use orbital view
        glLoadIdentity()
        camera.apply_orbit_view()
        
        # Draw environment
        altitude = target_pos[1]
        
        # Ground environment (when low altitude)
        if altitude < 200:
            draw_grass_field()
            draw_launch_pad()
            draw_environment()
            draw_mountains()
        
        # Stars (visible in space)
        if altitude > 300:
            stars.draw()
        
        # === REALISTIC EARTH VIEW FROM SPACE ===
        glPushMatrix()
        # Position Earth below - closer when at higher altitude for dramatic view
        earth_y_offset = -1050 if altitude < 500 else -800
        glTranslatef(0, earth_y_offset, -200)
        
        # Rotate Earth slightly for visual interest
        glRotatef(15, 1, 0, 0)  # Tilt
        glRotatef(altitude * 0.02, 0, 1, 0)  # Slow rotation as you ascend
        
        # Ocean base layer - deep blue
        set_material([0.02, 0.08, 0.25, 1.0], [0.05, 0.15, 0.45, 1.0], [0.3, 0.4, 0.6, 1.0], 40.0)
        draw_sphere(1000, 64, 64)
        
        # Continental features (slightly larger sphere with different color visible at overlaps)
        if altitude > 350:
            glPushMatrix()
            glRotatef(30, 0, 1, 0)
            set_material([0.1, 0.25, 0.08, 1.0], [0.15, 0.35, 0.12, 1.0], [0.2, 0.3, 0.2, 1.0], 20.0)
            # Draw land masses as partial sphere caps
            glTranslatef(200, 300, 800)
            draw_sphere(350, 24, 24)  # Land mass 1
            glPopMatrix()
            
            glPushMatrix()
            glRotatef(-60, 0, 1, 0)
            set_material([0.12, 0.28, 0.1, 1.0], [0.18, 0.38, 0.15, 1.0], [0.2, 0.3, 0.2, 1.0], 20.0)
            glTranslatef(-400, 100, 700)
            draw_sphere(280, 20, 20)  # Land mass 2
            glPopMatrix()
        
        # Cloud layer - white semi-transparent
        if altitude > 300:
            glEnable(GL_BLEND)
            glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
            glDisable(GL_LIGHTING)
            
            # Cloud wisps at various positions
            cloud_alpha = min(0.6, (altitude - 300) / 400.0)
            glColor4f(1.0, 1.0, 1.0, cloud_alpha)
            
            # Draw cloud layer sphere
            draw_sphere(1015, 48, 48)
            
            glEnable(GL_LIGHTING)
            glDisable(GL_BLEND)
        
        # Atmosphere glow - thin blue line at horizon
        if altitude > 200:
            glEnable(GL_BLEND)
            glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
            glDisable(GL_LIGHTING)
            
            # Bright blue atmosphere edge
            atmo_alpha = min(0.5, (altitude - 200) / 300.0)
            glColor4f(0.4, 0.7, 1.0, atmo_alpha)
            draw_sphere(1030, 48, 48)
            
            # Outer glow - fainter
            glColor4f(0.3, 0.5, 0.9, atmo_alpha * 0.4)
            draw_sphere(1050, 32, 32)
            
            glEnable(GL_LIGHTING)
            glDisable(GL_BLEND)
        
        glPopMatrix()
        
        # Sky gradient/space background color - CLEAR blue sky to black space
        if altitude < 100:
            # Ground level - bright blue sky
            glClearColor(0.4, 0.6, 0.9, 1.0)
        elif altitude < 500:
            # Atmosphere - fade from bright blue to dark blue to black
            t = altitude / 500.0
            # Smooth transition
            r = 0.4 * (1 - t)
            g = 0.6 * (1 - t) + 0.1 * t
            b = 0.9 * (1 - t * 0.5)
            glClearColor(r, g, b, 1.0)
        else:
            # Deep space - black with slight blue tint
            glClearColor(0.0, 0.0, 0.05, 1.0)
        
        
        rocket.draw()
        
        # Draw flame effects
        thruster_effect.draw()
        
        # Asteroids only appear at high altitude (past atmosphere)
        if altitude > 500:
            asteroids.draw()
        
        # Distant planets in space
        if altitude > 400:
            draw_distant_planet([800, 400, -1200], 150, [0.8, 0.5, 0.3, 1.0])  # Mars-like
            draw_distant_planet([-1000, 600, -1500], 200, [0.6, 0.7, 0.9, 1.0])  # Ice planet
            
            # === MASSIVE MOON - BILLBOARDED TO ALWAYS FACE CAMERA ===
            # Draw moon at a fixed world position - always faces camera
            # MOON POSITION: X=2000, Y=2300, Z=-800 (adjust these values!)
            glPushMatrix()
            glTranslatef(2000, 2300, -800)
            
            # Billboard - make moon always face the camera
            # Calculate angle to face camera
            import math
            dx = camera.pos[0] - 2000
            dy = camera.pos[1] - 2300
            dz = camera.pos[2] - (-800)
            
            # Rotate to face camera
            angle_y = math.degrees(math.atan2(dx, dz))
            angle_x = math.degrees(math.atan2(dy, math.sqrt(dx*dx + dz*dz)))
            glRotatef(-angle_y, 0, 1, 0)
            glRotatef(angle_x, 1, 0, 0)
            
            # Rotate moon 100 degrees (was -30, now +130 counter-clockwise from that)
            glRotatef(190, 180, 0, 1)
            
            glDisable(GL_LIGHTING)
            
            # Main moon body - light grey
            glColor3f(0.78, 0.78, 0.8)
            draw_sphere(500, 48, 48)
            
            # Dark maria spots - drawn as FLAT disks on the front face
            # These stay fixed on the moon surface facing the camera
            
            # Large dark region - upper left
            glPushMatrix()
            glTranslatef(-120, 100, 501)
            glColor3f(0.5, 0.5, 0.52)
            from simulation.utils import draw_disk
            draw_disk(0, 100, 32, 1)
            glPopMatrix()
            
            # Medium dark spot - center
            glPushMatrix()
            glTranslatef(-50, -30, 501)
            glColor3f(0.48, 0.48, 0.5)
            draw_disk(0, 80, 32, 1)
            glPopMatrix()
            
            # Dark spot - lower right
            glPushMatrix()
            glTranslatef(80, -100, 501)
            glColor3f(0.45, 0.45, 0.48)
            draw_disk(0, 90, 32, 1)
            glPopMatrix()
            
            # Small crater - upper right
            glPushMatrix()
            glTranslatef(150, 120, 501)
            glColor3f(0.52, 0.52, 0.54)
            draw_disk(0, 50, 24, 1)
            glPopMatrix()
            
            # Small crater - left side
            glPushMatrix()
            glTranslatef(-180, -50, 501)
            glColor3f(0.5, 0.5, 0.52)
            draw_disk(0, 45, 24, 1)
            glPopMatrix()
            
            # Tiny crater - bottom
            glPushMatrix()
            glTranslatef(20, -180, 501)
            glColor3f(0.53, 0.53, 0.55)
            draw_disk(0, 35, 20, 1)
            glPopMatrix()
            
            glEnable(GL_LIGHTING)
            glPopMatrix()
        
        # Draw HUD - Health bar (when capsule is active)
        if capsule.active:
            draw_health_bar(display, capsule.health, capsule.max_health)
            
            # Proximity warning - red flash when close to asteroids
            if altitude > 500:  # Only in asteroid zone
                closest_dist = asteroids.get_closest_distance(capsule.pos)
                # Calculate proximity (0 = far, 1 = very close)
                warning_threshold = 80.0  # Start warning at this distance
                if closest_dist < warning_threshold:
                    proximity = 1.0 - (closest_dist / warning_threshold)
                    draw_proximity_warning(display, proximity)
        
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
