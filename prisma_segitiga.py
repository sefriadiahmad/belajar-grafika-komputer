from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

TINGGI_WINDOW = 400
LEBAR_WINDOW = 400

# Dua segitiga sejajar membentuk prisma seperti atap rumah atau tenda.
TITIK_SUDUT = [
    (-2, -1, -1),  # depan kiri bawah
    (2, -1, -1),   # depan kanan bawah
    (0, 1.5, -1),  # depan puncak
    (-2, -1, 1),   # belakang kiri bawah
    (2, -1, 1),    # belakang kanan bawah
    (0, 1.5, 1),    # belakang puncak
]

RUSUK = [
    (0, 1), (1, 2), (2, 0),  # segitiga depan
    (3, 4), (4, 5), (5, 3),  # segitiga belakang
    (0, 3), (1, 4), (2, 5),  # penghubung
]

SISI = [
    (0, 1, 2),       # depan
    (3, 5, 4),       # belakang
    (0, 3, 4, 1),    # sisi kiri/bawah
    (1, 4, 5, 2),    # sisi kanan/bawah
    (2, 5, 3, 0),    # sisi bawah
]

WARNA_SISI = [
    (0.95, 0.25, 0.12),
    (0.85, 0.12, 0.08),
    (0.20, 0.55, 0.90),
    (0.12, 0.35, 0.75),
    (0.25, 0.75, 0.35),
]

_rot_x = 25.0
_rot_y = 35.0


def inisialisasi():
    glClearColor(1, 1, 1, 1)
    glEnable(GL_DEPTH_TEST)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, LEBAR_WINDOW / TINGGI_WINDOW, 0.1, 50.0)
    glMatrixMode(GL_MODELVIEW)


def tampilkan():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    gluLookAt(4, 4, 7, 0, 0, 0, 0, 1, 0)
    glRotatef(_rot_x, 1, 0, 0)
    glRotatef(_rot_y, 0, 1, 0)

    for sisi, warna in zip(SISI, WARNA_SISI):
        glColor3f(*warna)
        glBegin(GL_TRIANGLES if len(sisi) == 3 else GL_QUADS)
        for idx in sisi:
            glVertex3fv(TITIK_SUDUT[idx])
        glEnd()

    glColor3f(0, 0, 0)
    glLineWidth(2)
    glBegin(GL_LINES)
    for awal, akhir in RUSUK:
        glVertex3fv(TITIK_SUDUT[awal])
        glVertex3fv(TITIK_SUDUT[akhir])
    glEnd()

    glutSwapBuffers()


def keyboard(key, x, y):
    global _rot_x, _rot_y
    if key == GLUT_KEY_LEFT:
        _rot_y -= 5
    elif key == GLUT_KEY_RIGHT:
        _rot_y += 5
    elif key == GLUT_KEY_UP:
        _rot_x -= 5
    elif key == GLUT_KEY_DOWN:
        _rot_x += 5
    glutPostRedisplay()


_last_x = 0
_last_y = 0
_dragging = False


def mouse(button, state, x, y):
    global _dragging, _last_x, _last_y
    if button == GLUT_LEFT_BUTTON:
        if state == GLUT_DOWN:
            _dragging = True
            _last_x = x
            _last_y = y
        else:
            _dragging = False


def motion(x, y):
    global _rot_x, _rot_y, _last_x, _last_y
    if _dragging:
        _rot_y += (x - _last_x) * 0.5
        _rot_x += (y - _last_y) * 0.5
        _last_x = x
        _last_y = y
        glutPostRedisplay()


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(LEBAR_WINDOW, TINGGI_WINDOW)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Prisma Segitiga - Atap Rumah")
    inisialisasi()
    glutDisplayFunc(tampilkan)
    glutSpecialFunc(keyboard)
    glutMouseFunc(mouse)
    glutMotionFunc(motion)
    glutMainLoop()


if __name__ == "__main__":
    main()
