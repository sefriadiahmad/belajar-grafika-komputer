from math import cos, pi, sin

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

WIDTH, HEIGHT = 700, 700
rot_x, rot_y, zoom = 18.0, -25.0, 7.5
last_x, last_y, dragging = 0, 0, False
open_target, open_angle = False, 0.0


def box(cx, cy, cz, sx, sy, sz, *unused):
    """Draw one simple box outline, without internal mesh lines."""
    x, y, z = sx / 2, sy / 2, sz / 2
    corners = [
        (cx - x, cy - y, cz - z), (cx + x, cy - y, cz - z),
        (cx + x, cy + y, cz - z), (cx - x, cy + y, cz - z),
        (cx - x, cy - y, cz + z), (cx + x, cy - y, cz + z),
        (cx + x, cy + y, cz + z), (cx - x, cy + y, cz + z),
    ]
    edges = ((0, 1), (1, 2), (2, 3), (3, 0),
             (4, 5), (5, 6), (6, 7), (7, 4),
             (0, 4), (1, 5), (2, 6), (3, 7))
    glBegin(GL_LINES)
    for a, b in edges:
        glVertex3f(*corners[a])
        glVertex3f(*corners[b])
    glEnd()


def panel(cx, cy, cz, sx, sy, sz):
    """Draw one flat rectangle for a door panel."""
    x, y, z = sx / 2, sy / 2, sz / 2
    glBegin(GL_LINE_LOOP)
    glVertex3f(cx - x, cy - y, cz - z)
    glVertex3f(cx + x, cy - y, cz - z)
    glVertex3f(cx + x, cy + y, cz - z)
    glVertex3f(cx - x, cy + y, cz - z)
    glEnd()


def cylinder_x(x1, x2, y, z, radius=0.05, segments=12):
    glBegin(GL_QUAD_STRIP)
    for i in range(segments + 1):
        a = 2 * pi * i / segments
        glVertex3f(x1, y + radius * cos(a), z + radius * sin(a))
        glVertex3f(x2, y + radius * cos(a), z + radius * sin(a))
    glEnd()


def cylinder_y(x, y1, y2, z, radius=0.06, segments=12):
    glBegin(GL_QUAD_STRIP)
    for i in range(segments + 1):
        a = 2 * pi * i / segments
        glVertex3f(x + radius * cos(a), y1, z + radius * sin(a))
        glVertex3f(x + radius * cos(a), y2, z + radius * sin(a))
    glEnd()


def wardrobe():
    # Main hollow cabinet.
    box(-1.7, 0, 0, 0.18, 4.8, 1.8, 1, 8, 3)
    box(1.7, 0, 0, 0.18, 4.8, 1.8, 1, 8, 3)
    box(0, 2.3, 0, 3.4, 0.18, 1.8, 6, 1, 3)
    box(0, -2.3, 0, 3.4, 0.18, 1.8, 6, 1, 3)
    box(0, 0, 0.82, 3.4, 4.5, 0.10, 6, 8, 1)

    # Shelves and hanging rods.
    for y in (-1.4, -0.2, 1.0):
        box(0.45, y, 0, 2.25, 0.10, 1.55, 5, 1, 3)
    box(-0.65, -0.2, 0, 0.08, 4.2, 1.55, 1, 7, 3)
    cylinder_x(-1.55, 0.55, 1.45, -0.45, 0.06)

    # Hinges.
    for x in (-1.7, 1.7):
        for y in (-1.7, 0, 1.7):
            cylinder_y(x, y - 0.16, y + 0.16, -0.96)

    # Doors, panels, and handles.
    for side in (-1, 1):
        glPushMatrix()
        glTranslatef(side * 0.86, 0, -1.0)
        glRotatef(side * open_angle, 0, 1, 0)
        box(0, 0, 0, 1.65, 4.45, 0.12, 5, 8, 1)
        panel(0, 1.05, -0.08, 1.25, 1.35, 0.05)
        panel(0, -0.95, -0.08, 1.25, 1.35, 0.05)
        box(-side * 0.60, 0, -0.12, 0.06, 1.0, 0.06, 1, 4, 1)
        glPopMatrix()


def floor_grid():
    glBegin(GL_LINES)
    for i in range(-8, 9):
        glVertex3f(i * 0.5, -2.6, -4); glVertex3f(i * 0.5, -2.6, 4)
        glVertex3f(-4, -2.6, i * 0.5); glVertex3f(4, -2.6, i * 0.5)
    glEnd()


def display():
    global open_angle
    target = 70.0 if open_target else 0.0
    open_angle += (target - open_angle) * 0.12
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    gluLookAt(0, 0.4, zoom, 0, 0, 0, 0, 1, 0)
    glRotatef(rot_x, 1, 0, 0)
    glRotatef(rot_y, 0, 1, 0)
    glColor3f(0, 0, 0)
    glLineWidth(1)
    wardrobe()
    glutSwapBuffers()
    if abs(target - open_angle) > 0.1:
        glutPostRedisplay()


def reshape(width, height):
    global WIDTH, HEIGHT
    WIDTH, HEIGHT = width, max(height, 1)
    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, width / float(height), 0.1, 50)
    glMatrixMode(GL_MODELVIEW)


def keyboard(key, _x, _y):
    global zoom, open_target
    if key in (b"+", b"="):
        zoom = max(4, zoom - 0.5)
    elif key in (b"-", b"_"):
        zoom = min(15, zoom + 0.5)
    elif key in (b"o", b"O"):
        open_target = not open_target
    elif key in (b"q", b"Q", b"\x1b"):
        raise SystemExit
    glutPostRedisplay()


def special(key, _x, _y):
    global rot_x, rot_y
    if key == GLUT_KEY_LEFT: rot_y -= 5
    elif key == GLUT_KEY_RIGHT: rot_y += 5
    elif key == GLUT_KEY_UP: rot_x -= 5
    elif key == GLUT_KEY_DOWN: rot_x += 5
    glutPostRedisplay()


def mouse(button, state, x, y):
    global dragging, last_x, last_y
    if button == GLUT_LEFT_BUTTON:
        dragging = state == GLUT_DOWN
        last_x, last_y = x, y


def motion(x, y):
    global rot_x, rot_y, last_x, last_y
    if dragging:
        rot_y += (x - last_x) * 0.5
        rot_x += (y - last_y) * 0.5
        last_x, last_y = x, y
        glutPostRedisplay()


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(WIDTH, HEIGHT)
    glutCreateWindow(b"Lemari Wireframe Hitam Putih")
    glEnable(GL_DEPTH_TEST)
    glDisable(GL_LIGHTING)
    glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special)
    glutMouseFunc(mouse)
    glutMotionFunc(motion)
    glutMainLoop()


if __name__ == "__main__":
    main()
