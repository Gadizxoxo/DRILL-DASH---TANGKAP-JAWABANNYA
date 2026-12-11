"""Konfigurasi dan inisialisasi Pygame untuk Math Drop."""
from pathlib import Path
import pygame

# Inisialisasi harus dilakukan sebelum membuat display maupun font.
pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 900, 650
FPS = 60
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("DRILLDASH | Tangkap Jawabannya")
CLOCK = pygame.time.Clock()

DATA_FILE = Path(__file__).with_name("drill_dash_players.json")

# Palet warna pink
BG = (255, 239, 247)
BG_DARK = (255, 220, 236)
PINK = (239, 105, 165)
PINK_DARK = (205, 66, 130)
PINK_LIGHT = (255, 190, 218)
ROSE = (255, 132, 180)
PURPLE = (151, 119, 205)
PURPLE_DARK = (104, 79, 155)
WHITE = (255, 255, 255)
INK = (74, 52, 75)
MUTED = (135, 105, 132)
GREEN = (89, 177, 139)
RED = (221, 76, 112)
GOLD = (244, 183, 83)

def get_font(size, bold=False):
    """Mengambil font sistem; gunakan font bawaan Pygame sebagai cadangan."""
    candidates = ["arial", "segoeui", "calibri", "dejavusans"]
    for name in candidates:
        path = pygame.font.match_font(name, bold=bold)
        if path:
            return pygame.font.Font(path, size)
    return pygame.font.Font(None, size)

FONT_SMALL = get_font(17)
FONT = get_font(21)
FONT_MED = get_font(27, True)
FONT_BIG = get_font(48, True)
FONT_TITLE = get_font(62, True)
FONT_HUGE = get_font(76, True)

LEVELS = {
    "EASY": {
        "label": "Easy", "description": "Pemanasan yang santai",
        "speed": 2.0, "choices": 4, "lives": 5, "max_number": 20,
        "operations": ["+", "−"], "color": GREEN,
    },
    "MEDIUM": {
        "label": "Medium", "description": "Angka lebih besar, hitungan lebih menantang",
        "speed": 3.3, "choices": 5, "lives": 4, "max_number": 80,
        "operations": ["+", "−", "×"], "color": PURPLE,
    },
    "HARD": {
        "label": "Hard", "description": "Uji kecepatan dan ketelitianmu",
        "speed": 4.3, "choices": 6, "lives": 3, "max_number": 70,
        "operations": ["+", "−", "×", "÷"], "color": RED,
    },
}

BUBBLE_COLORS = [
    (255, 174, 205), (194, 177, 241), (255, 211, 151),
    (164, 220, 205), (255, 193, 173), (205, 190, 255),
]
