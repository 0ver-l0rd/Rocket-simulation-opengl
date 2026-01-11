import math
from OpenGL.GL import *
from OpenGL.GLU import *

def draw_cylinder(radius_base, radius_top, height, slices, stacks):
    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)
    gluQuadricTexture(quadric, GL_TRUE)
    gluCylinder(quadric, radius_base, radius_top, height, slices, stacks)
    gluDeleteQuadric(quadric)

def draw_disk(inner_radius, outer_radius, slices, loops):
    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)
    gluDisk(quadric, inner_radius, outer_radius, slices, loops)
    gluDeleteQuadric(quadric)

def draw_sphere(radius, slices, stacks):
    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)
    gluQuadricTexture(quadric, GL_TRUE)
    gluSphere(quadric, radius, slices, stacks)
    gluDeleteQuadric(quadric)

def set_material(ambient, diffuse, specular, shininess):
    glMaterialfv(GL_FRONT, GL_AMBIENT, ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, specular)
    glMaterialf(GL_FRONT, GL_SHININESS, shininess)

def deg2rad(deg):
    return deg * math.pi / 180.0
