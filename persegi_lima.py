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

    # 1. PERSEGI LIMA (Hijau) - tengah
    glColor3f(0.0, 1.0, 0.0)  # Hijau
    cx, cy = 200, 200  # Titik pusat
    r = 60 # Jari-jari
    sisi = 5 # Jumlah sisi
    glBegin(GL_POLYGON)
    for i in range(sisi):
        sudut = math.pi / 2 + 2 * math.pi * i / sisi
        x = cx + r * math.cos(sudut)
        y = cy + r * math.sin(sudut)
        glVertex2f(x, y)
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