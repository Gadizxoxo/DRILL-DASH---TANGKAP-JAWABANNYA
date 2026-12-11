"""Pengelola musik latar. Game tetap berjalan jika file musik tidak tersedia."""
from pathlib import Path
import pygame

MUSIC_FILENAME = "Hearts2Hearts - RUDE_ _ Official Instrumental [KXdLFlIh0jw].mp3"

class MusicController:
    def __init__(self, filename=MUSIC_FILENAME, volume=0.35):
        self.path = Path(__file__).with_name(filename)
        self.enabled = False
        self.available = False
        try:
            if self.path.exists():
                if not pygame.mixer.get_init():
                    pygame.mixer.init()
                pygame.mixer.music.load(str(self.path))
                pygame.mixer.music.set_volume(volume)
                pygame.mixer.music.play(-1)
                self.enabled = True
                self.available = True
        except (pygame.error, OSError):
            self.enabled = False
            self.available = False

    def toggle(self):
        if not self.available:
            self.enabled = False
            return
        try:
            if self.enabled:
                pygame.mixer.music.pause()
                self.enabled = False
            else:
                pygame.mixer.music.unpause()
                self.enabled = True
        except pygame.error:
            self.enabled = False
            self.available = False
