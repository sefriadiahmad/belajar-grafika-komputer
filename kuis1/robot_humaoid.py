# [1] IMPORT LIBRARY
import math
import random

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *


# [2] KONSTANTA / PENGATURAN AWAL
LEBAR_WINDOW = 420
TINGGI_WINDOW = 440


# [3] FUNGSI INISIALISASI
def inisialisasi():
    # Warna langit malam (R, G, B, Alpha).
    glClearColor(0.05, 0.05, 0.15, 1.0)

    # Mengatur sistem koordinat 2D.
    # gluOrtho2D(kiri, kanan, bawah, atas): (0,0) ada di KIRI-BAWAH,
    # berbeda dengan Turtle yang (0,0)-nya di TENGAH layar.
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, LEBAR_WINDOW, 0, TINGGI_WINDOW)
    glMatrixMode(GL_MODELVIEW)


# Helper menggambar bentuk dasar.
def gambar_lingkaran(x, y, radius, r, g, b):
    gambar_elips(x, y, radius, radius, r, g, b)


def gambar_elips(x, y, radius_x, radius_y, r, g, b):
    glColor3f(r, g, b)
    glBegin(GL_POLYGON)
    for sudut in range(0, 361, 6):
        radian = math.radians(sudut)
        glVertex2f(x + radius_x * math.cos(radian),
                   y + radius_y * math.sin(radian))
    glEnd()


def gambar_poligon(titik, r, g, b):
    glColor3f(r, g, b)
    glBegin(GL_POLYGON)
    for x, y in titik:
        glVertex2f(x, y)
    glEnd()


def gambar_garis(x1, y1, x2, y2, tebal, r, g, b):
    """Garis berujung bulat untuk lengan, antena, dan jari."""
    glColor3f(r, g, b)
    glLineWidth(tebal)
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()
    gambar_lingkaran(x1, y1, tebal / 2, r, g, b)
    gambar_lingkaran(x2, y2, tebal / 2, r, g, b)


def gambar_busur(x, y, radius, sudut_awal, sudut_akhir, tebal, r, g, b):
    """Menggambar busur memakai GL_LINE_STRIP; sudut dalam derajat."""
    glColor3f(r, g, b)
    glLineWidth(tebal)
    glBegin(GL_LINE_STRIP)
    for sudut in range(sudut_awal, sudut_akhir + 1, 3):
        radian = math.radians(sudut)
        glVertex2f(x + radius * math.cos(radian),
                   y + radius * math.sin(radian))
    glEnd()


def gambar_mata(x, y):
    """Lingkaran bertumpuk memberi efek cahaya mata."""
    gambar_lingkaran(x, y, 17, 0.0, 0.38, 0.52)
    gambar_lingkaran(x, y, 13, 0.0, 0.82, 1.0)
    gambar_lingkaran(x, y, 8, 0.58, 0.97, 1.0)
    gambar_lingkaran(x - 3, y + 4, 3, 1.0, 1.0, 1.0)


def gambar_bintang():
    """Bintang deterministik supaya posisi tidak berubah saat refresh."""
    random.seed(42)
    glColor3f(1.0, 1.0, 1.0)
    glPointSize(2.0)
    glBegin(GL_POINTS)
    for _ in range(80):
        glVertex2f(random.randint(5, 395), random.randint(100, 395))
    glEnd()
    glPointSize(1.0)


# [4] FUNGSI DISPLAY CALLBACK (fungsi menggambar)
def tampilkan():
    glClear(GL_COLOR_BUFFER_BIT)

    # Latar ruang dan permukaan bulan harus dirender sebelum robot.
    gambar_bintang()
    gambar_elips(200, -70, 310, 155, 0.68, 0.71, 0.74)
    gambar_elips(65, 28, 37, 14, 0.46, 0.49, 0.53)
    gambar_elips(325, 43, 48, 18, 0.46, 0.49, 0.53)
    gambar_elips(280, 12, 20, 9, 0.55, 0.58, 0.61)
    gambar_elips(115, 64, 22, 10, 0.55, 0.58, 0.61)

    putih = (0.93, 0.96, 0.97)
    abu = (0.48, 0.54, 0.58)
    abu_gelap = (0.20, 0.24, 0.28)
    hitam = (0.03, 0.06, 0.09)
    cyan = (0.0, 0.82, 1.0)
    merah = (0.94, 0.12, 0.15)

    # Kaki: paha, lutut, betis membulat, sepatu bersol datar.
    gambar_garis(160, 135, 160, 98, 27, *abu)
    gambar_garis(240, 135, 240, 98, 27, *abu)
    for x in (160, 240):
        gambar_lingkaran(x, 91, 17, *abu_gelap)
        gambar_lingkaran(x, 91, 6, *merah)
        gambar_garis(x, 78, x, 39, 31, *putih)
    gambar_poligon([(129, 23), (180, 23), (184, 29), (177, 42),
                     (140, 44), (127, 36)], *putih)
    gambar_poligon([(220, 23), (271, 23), (273, 36), (260, 44),
                     (223, 42), (216, 29)], *putih)
    gambar_garis(130, 23, 180, 23, 5, *abu_gelap)
    gambar_garis(220, 23, 270, 23, 5, *abu_gelap)

    # Tangan kiri menggantung, lengan bawah melebar menuju telapak.
    gambar_lingkaran(126, 247, 20, *abu)
    gambar_garis(124, 234, 118, 190, 22, *putih)
    gambar_lingkaran(118, 181, 16, *abu_gelap)
    gambar_lingkaran(118, 181, 6, *merah)
    gambar_garis(118, 168, 113, 124, 30, *putih)
    gambar_elips(112, 113, 20, 16, *putih)

    # Tangan kanan terangkat, jari menyebar dengan ujung bulat.
    gambar_lingkaran(274, 247, 20, *abu)
    gambar_garis(285, 255, 307, 296, 22, *putih)
    gambar_lingkaran(310, 304, 16, *abu_gelap)
    gambar_lingkaran(310, 304, 6, *merah)
    gambar_garis(319, 314, 337, 349, 30, *putih)
    gambar_elips(341, 360, 21, 18, *putih)
    for x1, y1, x2, y2 in [(326, 371, 318, 390), (336, 376, 334, 399),
                            (346, 376, 351, 398), (355, 369, 366, 388)]:
        gambar_garis(x1, y1, x2, y2, 7, *putih)

    # Dada berupa elips besar; bagian bawah tertutup panel perut silinder.
    gambar_elips(200, 211, 78, 64, *putih)
    gambar_elips(200, 163, 55, 29, 0.82, 0.86, 0.88)
    for y in (151, 160, 169, 178):
        gambar_busur(200, y + 18, 46, 205, 335, 3, *abu)
    gambar_lingkaran(200, 215, 27, *abu_gelap)
    gambar_lingkaran(200, 215, 19, *cyan)
    gambar_lingkaran(194, 221, 5, 0.78, 0.98, 1.0)

    # Leher, kepala oval, telinga mengikuti sisi kepala.
    gambar_elips(200, 261, 27, 13, *abu)
    gambar_elips(200, 316, 82, 61, *putih)
    gambar_elips(121, 316, 17, 29, *abu)
    gambar_elips(279, 316, 17, 29, *abu)
    gambar_elips(200, 313, 62, 37, *hitam)
    gambar_mata(176, 318)
    gambar_mata(224, 318)
    gambar_busur(200, 311, 25, 205, 335, 4, *cyan)

    # Antena miring pada sisi kiri atas kepala.
    gambar_garis(151, 361, 135, 386, 5, *abu_gelap)
    gambar_lingkaran(132, 390, 8, *merah)

    glLineWidth(1)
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
