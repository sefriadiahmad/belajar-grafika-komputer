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

    # Warna biru
    glColor3f(0.0, 0.0, 1.0)

    # Menghitung titik-titik sudut segitiga sama sisi.
    # Sisi = 200, tinggi = sisi * sqrt(3) / 2, titik beratnya di (200, 200).
    sisi = 200
    tinggi = sisi * math.sqrt(3) / 2
    y_alas = 200 - tinggi / 3
    x_kiri, x_kanan = 200 - sisi / 2, 200 + sisi / 2
    x_puncak = 200

    # Gambar segitiga sama sisi memakai GL_TRIANGLES
    glBegin(GL_TRIANGLES)
    glVertex2f(x_kiri, y_alas)    # titik kiri alas
    glVertex2f(x_kanan, y_alas)   # titik kanan alas
    glVertex2f(x_puncak, y_alas + tinggi)  # titik puncak
    glEnd()

    # Menggambar sisi segitiga memakai GL_LINE_LOOP
    glLineWidth(3)
    glBegin(GL_LINE_LOOP)
    glVertex2f(x_kiri, y_alas)
    glVertex2f(x_kanan, y_alas)
    glVertex2f(x_puncak, y_alas + tinggi)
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