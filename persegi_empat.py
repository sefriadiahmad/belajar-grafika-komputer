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

    # 1. BALOK HORIZONTAL (Hijau) - kiri
    glColor3f(0.0, 1.0, 0.0)  # Hijau
    glBegin(GL_QUADS)
    glVertex2f(30, 150)   # kiri bawah
    glVertex2f(200, 150)  # kanan bawah
    glVertex2f(200, 190)  # kanan atas
    glVertex2f(30, 190)   # kiri atas
    glEnd()

    # 2. PERSEGI EMPAT SAMA SISI (Merah) - tengah
    glColor3f(1.0, 0.0, 0.0)  # Merah
    glBegin(GL_QUADS)
    glVertex2f(220, 150)  # kiri bawah
    glVertex2f(310, 150)  # kanan bawah
    glVertex2f(310, 240)  # kanan atas
    glVertex2f(220, 240)  # kiri atas
    glEnd()

    # 3. BALOK VERTIKAL (Biru) - kanan
    glColor3f(0.0, 0.0, 1.0)  # Biru
    glBegin(GL_QUADS)
    glVertex2f(330, 150)  # kiri bawah
    glVertex2f(370, 150)  # kanan bawah
    glVertex2f(370, 330)  # kanan atas
    glVertex2f(330, 330)  # kiri atas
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