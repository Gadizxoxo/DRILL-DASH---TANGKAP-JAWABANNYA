"""Fungsi gambar yang dipakai bersama oleh layar-layar game."""
import pygame
from settings import BG, BG_DARK, WHITE, INK, PINK, PINK_DARK, MUTED, get_font

def draw_text(surface, text, font, color, center, shadow=False):
    rendered = font.render(str(text), True, color)
    rect = rendered.get_rect(center=(int(center[0]), int(center[1])))
    if shadow:
        shadow_surface = font.render(str(text), True, (235, 205, 220))
        shadow_rect = shadow_surface.get_rect(center=(int(center[0]) + 2, int(center[1]) + 3))
        surface.blit(shadow_surface, shadow_rect)
    surface.blit(rendered, rect)

def rounded_rect(surface, rect, color, radius=12, border=None, border_width=0):
    pygame.draw.rect(surface, color, rect, border_radius=radius)
    if border is not None and border_width > 0:
        pygame.draw.rect(surface, border, rect, width=border_width, border_radius=radius)

def draw_background():
    # Gradasi vertikal sederhana tanpa membuat surface baru setiap frame.
    screen = pygame.display.get_surface()
    if screen is None:
        return
    h = screen.get_height()
    for y in range(h):
        t = y / max(1, h - 1)
        color = tuple(int(BG[i] * (1 - t) + BG_DARK[i] * t) for i in range(3))
        pygame.draw.line(screen, color, (0, y), (screen.get_width(), y))

def draw_button(rect, label, mouse_pos, color=PINK, font=None):
    if font is None:
        font = get_font(20, True)
    hovered = rect.collidepoint(mouse_pos)
    fill = tuple(min(255, int(c * (1.08 if hovered else 1))) for c in color)
    pygame.draw.rect(pygame.display.get_surface(), fill, rect, border_radius=13)
    pygame.draw.rect(pygame.display.get_surface(), WHITE, rect, width=2, border_radius=13)
    draw_text(pygame.display.get_surface(), label, font, WHITE, rect.center)

def draw_star(surface, x, y, radius, color):
    import math
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        r = radius if i % 2 == 0 else radius * 0.45
        points.append((x + math.cos(angle) * r, y + math.sin(angle) * r))
    pygame.draw.polygon(surface, color, points)
