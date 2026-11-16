# [1] IMPORT LIBRARY
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *


# [2] KONSTANTA / PENGATURAN AWAL
LEBAR_WINDOW = 400
TINGGI_WINDOW = 400


# [3] FUNGSI INISIALISASI
def inisialisasi():
    # Warna latar belakang window (R, G, B, Alpha) -> putih
    glClearColor(1.0, 1.0, 1.0, 1.0)

    # Mengatur sistem koordinat 2D.
    # gluOrtho2D(kiri, kanan, bawah, atas): (0,0) ada di KIRI-BAWAH,
    # berbeda dengan Turtle yang (0,0)-nya di TENGAH layar.
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, LEBAR_WINDOW, 0, TINGGI_WINDOW)
    glMatrixMode(GL_MODELVIEW)


# [4] FUNGSI DISPLAY CALLBACK (fungsi menggambar)
def tampilkan():
    # Bersihkan layar
    glClear(GL_COLOR_BUFFER_BIT)

    # Warna merah
    glColor3f(1.0, 0.0, 0.0)

    # Tebal garis
    glLineWidth(6)

    # Gambar hashtag pagar "#" memakai GL_LINES
    # (x1, y1, x2, y2) untuk setiap ruas garis
    garis = [
        # Dua garis vertikal (miring)
        (150, 100, 190, 300),
        (210, 100, 250, 300),
        # Dua garis horizontal
        (122, 175, 268, 175),
        (132, 235, 278, 235),
    ]

    glBegin(GL_LINES)
    for x1, y1, x2, y2 in garis:
        glVertex2f(x1, y1)
        glVertex2f(x2, y2)
    glEnd()

    # Menampilkan hasil gambar di layar
    glFlush()

    

# [5] FUNGSI MAIN (PROGRAM UTAMA)
def main():
    glutInit()

    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(LEBAR_WINDOW, TINGGI_WINDOW)
    glutInitWindowPosition(100, 100)

    glutCreateWindow(b"Contoh 00 - Titik Sederhana")
    inisialisasi()
    glutDisplayFunc(tampilkan)
    glutMainLoop()


# [6] ENTRY POINT
if __name__ == "__main__":
    main()