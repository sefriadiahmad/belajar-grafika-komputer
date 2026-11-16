# [1] IMPORT LIBRARY
import math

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

    # 1. ATAP (Segitiga) - Coklat
    glColor3f(0.6, 0.3, 0.1)  # Coklat
    glBegin(GL_TRIANGLES)
    glVertex2f(50, 220)   # kiri bawah atap
    glVertex2f(350, 220)  # kanan bawah atap
    glVertex2f(200, 330)  # puncak atap
    glEnd()

    # Outline atap
    glLineWidth(2)
    glColor3f(0.3, 0.15, 0.05)
    glBegin(GL_LINE_LOOP)
    glVertex2f(50, 220)
    glVertex2f(350, 220)
    glVertex2f(200, 330)
    glEnd()

    # 2. BADAN RUMAH (Balok vertikal) - Kuning muda
    glColor3f(1.0, 0.9, 0.6)  # Kuning muda
    glBegin(GL_QUADS)
    glVertex2f(80, 80)    # kiri bawah
    glVertex2f(320, 80)   # kanan bawah
    glVertex2f(320, 220)  # kanan atas
    glVertex2f(80, 220)   # kiri atas
    glEnd()

    # Outline badan rumah
    glLineWidth(2)
    glColor3f(0.6, 0.5, 0.3)
    glBegin(GL_LINE_LOOP)
    glVertex2f(80, 80)
    glVertex2f(320, 80)
    glVertex2f(320, 220)
    glVertex2f(80, 220)
    glEnd()

    # 3. PINTU (di tengah) - Coklat tua
    glColor3f(0.4, 0.2, 0.1)  # Coklat tua
    glBegin(GL_QUADS)
    glVertex2f(170, 80)   # kiri bawah
    glVertex2f(230, 80)   # kanan bawah
    glVertex2f(230, 170)  # kanan atas
    glVertex2f(170, 170)  # kiri atas
    glEnd()

    # Gagang pintu
    glColor3f(0.8, 0.7, 0.2)  # Emas
    glPointSize(6)
    glBegin(GL_POINTS)
    glVertex2f(222, 125)
    glEnd()

    # Outline pintu
    glLineWidth(2)
    glColor3f(0.2, 0.1, 0.05)
    glBegin(GL_LINE_LOOP)
    glVertex2f(170, 80)
    glVertex2f(230, 80)
    glVertex2f(230, 170)
    glVertex2f(170, 170)
    glEnd()

    # 4. JENDELA KIRI - Biru muda
    glColor3f(0.6, 0.8, 1.0)  # Biru muda
    glBegin(GL_QUADS)
    glVertex2f(100, 120)  # kiri bawah
    glVertex2f(150, 120)  # kanan bawah
    glVertex2f(150, 170)  # kanan atas
    glVertex2f(100, 170)  # kiri atas
    glEnd()

    # Garis silang jendela kiri
    glColor3f(0.3, 0.5, 0.7)
    glLineWidth(1)
    glBegin(GL_LINES)
    glVertex2f(100, 120)
    glVertex2f(150, 170)
    glVertex2f(150, 120)
    glVertex2f(100, 170)
    glEnd()

    # Outline jendela kiri
    glLineWidth(2)
    glColor3f(0.3, 0.5, 0.7)
    glBegin(GL_LINE_LOOP)
    glVertex2f(100, 120)
    glVertex2f(150, 120)
    glVertex2f(150, 170)
    glVertex2f(100, 170)
    glEnd()

    # 5. JENDELA KANAN - Biru muda
    glColor3f(0.6, 0.8, 1.0)  # Biru muda
    glBegin(GL_QUADS)
    glVertex2f(250, 120)  # kiri bawah
    glVertex2f(300, 120)  # kanan bawah
    glVertex2f(300, 170)  # kanan atas
    glVertex2f(250, 170)  # kiri atas
    glEnd()

    # Garis silang jendela kanan
    glColor3f(0.3, 0.5, 0.7)
    glLineWidth(1)
    glBegin(GL_LINES)
    glVertex2f(250, 120)
    glVertex2f(300, 170)
    glVertex2f(300, 120)
    glVertex2f(250, 170)
    glEnd()

    # Outline jendela kanan
    glLineWidth(2)
    glColor3f(0.3, 0.5, 0.7)
    glBegin(GL_LINE_LOOP)
    glVertex2f(250, 120)
    glVertex2f(300, 120)
    glVertex2f(300, 170)
    glVertex2f(250, 170)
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