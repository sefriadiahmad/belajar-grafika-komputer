from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

TINGGI_WINDOW = 400
LEBAR_WINDOW = 400

# Badan rumah: kubus panjang. Atap: prisma segitiga.
TITIK_SUDUT = [
    # Badan rumah, z depan = -1 dan z belakang = 1
    (-2, -1, -1), (2, -1, -1), (2, 1, -1), (-2, 1, -1),
    (-2, -1, 1),  (2, -1, 1),  (2, 1, 1),  (-2, 1, 1),
    # Puncak atap di sisi kiri dan kanan rumah.
    (-2, 2.5, 0), (2, 2.5, 0),
]

RUSUK = [
    # Rusuk badan rumah
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7),
    # Prisma atap segitiga pada sisi kiri/kanan.
    (3, 7), (7, 8), (8, 3),
    (2, 6), (6, 9), (9, 2),
    (3, 2), (7, 6), (8, 9),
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
    # Lihat dari depan rumah: bidang segitiga berada di z = -1.
    gluLookAt(4, 4, -7, 0, 0, 0, 0, 1, 0)
    glRotatef(_rot_x, 1, 0, 0)
    glRotatef(_rot_y, 0, 1, 0)

    # Wireframe saja: tanpa warna atau bidang isi.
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
    glutCreateWindow(b"Rumah 3D - Wireframe")
    inisialisasi()
    glutDisplayFunc(tampilkan)
    glutSpecialFunc(keyboard)
    glutMouseFunc(mouse)
    glutMotionFunc(motion)
    glutMainLoop()


if __name__ == "__main__":
    main()
