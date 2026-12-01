from math import cos, pi, sin

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

WIDTH, HEIGHT = 700, 700
rot_x, rot_y, zoom = 18.0, -25.0, 8.0
last_x, last_y, dragging = 0, 0, False


def box(cx, cy, cz, sx, sy, sz):
    """Draw simple box outline."""
    x, y, z = sx / 2, sy / 2, sz / 2
    points = [
        (cx - x, cy - y, cz - z), (cx + x, cy - y, cz - z),
        (cx + x, cy + y, cz - z), (cx - x, cy + y, cz - z),
        (cx - x, cy - y, cz + z), (cx + x, cy - y, cz + z),
        (cx + x, cy + y, cz + z), (cx - x, cy + y, cz + z),
    ]
    edges = ((0, 1), (1, 2), (2, 3), (3, 0),
             (4, 5), (5, 6), (6, 7), (7, 4),
             (0, 4), (1, 5), (2, 6), (3, 7))
    glBegin(GL_LINES)
    for start, end in edges:
        glVertex3fv(points[start])
        glVertex3fv(points[end])
    glEnd()


def cylinder(cx, cy, cz, radius, height, segments=16):
    """Draw vertical cylinder outline."""
    for y in (cy, cy + height):
        glBegin(GL_LINE_LOOP)
        for i in range(segments):
            angle = 2 * pi * i / segments
            glVertex3f(cx + radius * cos(angle), y, cz + radius * sin(angle))
        glEnd()
    glBegin(GL_LINES)
    for i in range(0, segments, 2):
        angle = 2 * pi * i / segments
        glVertex3f(cx + radius * cos(angle), cy, cz + radius * sin(angle))
        glVertex3f(cx + radius * cos(angle), cy + height, cz + radius * sin(angle))
    glEnd()


def wheel(cx, cy, cz, radius, segments=12):
    """Draw side view of ignition wheel."""
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        angle = 2 * pi * i / segments
        glVertex3f(cx + radius * cos(angle), cy + radius * sin(angle), cz)
    glEnd()
    glBegin(GL_LINES)
    for i in range(0, segments, 3):
        angle = 2 * pi * i / segments
        glVertex3f(cx, cy, cz)
        glVertex3f(cx + radius * cos(angle), cy + radius * sin(angle), cz)
    glEnd()


def gas_lighter():
    # Gas reservoir body.
    cylinder(0, -2.5, 0, 1.15, 4.2, 20)

    # Bottom and top rings.
    cylinder(0, -2.62, 0, 1.25, 0.12, 20)
    cylinder(0, 1.70, 0, 1.05, 0.12, 20)

    # Narrow neck and metal head.
    cylinder(0, 1.82, 0, 0.42, 0.62, 14)
    box(0, 2.45, 0, 1.15, 0.34, 0.85)

    # Push button.
    box(0, 2.78, 0, 0.45, 0.32, 0.45)

    # Ignition wheel on front side.
    wheel(0, 2.55, -0.48, 0.30, 12)

    # Wind shield around flame outlet.
    glBegin(GL_LINE_STRIP)
    glVertex3f(-0.48, 2.55, 0)
    glVertex3f(-0.48, 3.25, 0)
    glVertex3f(0.48, 3.25, 0)
    glVertex3f(0.48, 2.55, 0)
    glEnd()

    # Small flame outline.
    glBegin(GL_LINE_STRIP)
    glVertex3f(0, 3.25, 0)
    glVertex3f(-0.18, 3.62, 0)
    glVertex3f(0, 3.95, 0)
    glVertex3f(0.18, 3.62, 0)
    glVertex3f(0, 3.25, 0)
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    gluLookAt(0, 0.4, zoom, 0, 0.5, 0, 0, 1, 0)
    glRotatef(rot_x, 1, 0, 0)
    glRotatef(rot_y, 0, 1, 0)
    glColor3f(0, 0, 0)
    glLineWidth(2)
    gas_lighter()
    glutSwapBuffers()


def reshape(width, height):
    global WIDTH, HEIGHT
    WIDTH, HEIGHT = width, max(height, 1)
    glViewport(0, 0, WIDTH, HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, WIDTH / float(HEIGHT), 0.1, 50)
    glMatrixMode(GL_MODELVIEW)


def keyboard(key, _x, _y):
    global zoom
    if key in (b"+", b"="):
        zoom = max(4, zoom - 0.5)
    elif key in (b"-", b"_"):
        zoom = min(15, zoom + 0.5)
    elif key in (b"q", b"Q", b"\x1b"):
        raise SystemExit
    glutPostRedisplay()


def special(key, _x, _y):
    global rot_x, rot_y
    if key == GLUT_KEY_LEFT:
        rot_y -= 5
    elif key == GLUT_KEY_RIGHT:
        rot_y += 5
    elif key == GLUT_KEY_UP:
        rot_x -= 5
    elif key == GLUT_KEY_DOWN:
        rot_x += 5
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
    glutCreateWindow(b"Korek Api Gas Wireframe")
    glClearColor(1, 1, 1, 1)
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
