"""Drill Dash - file utama game."""
import pygame
import random
import sys
import math

from settings import *
from visuals import *
from storage import PlayerStorage
from music import MusicController

# ---------- OBJEK GAME ----------
class DRILLDASH:
    def __init__(self):
        self.music = MusicController()
        self.music_on = self.music.enabled
        self.music_available = self.music.available
        self.state = "login"
        self.player_name = ""
        self.name_input = ""
        self.login_error = ""
        self.storage = PlayerStorage()
        self.players_data = self.storage.players
        self.state_before_leaderboard = "menu"
        self.level_key = "EASY"
        self.score = 0
        self.lives = 5
        self.speed = 2.0
        self.player_x = WIDTH // 2
        self.player_y = HEIGHT - 76
        self.player_width = 112
        self.keys = set()
        self.items = []
        self.question = ""
        self.answer = 0
        self.round_number = 0
        self.feedback = ""
        self.feedback_timer = 0
        self.best_scores = {"EASY": 0, "MEDIUM": 0, "HARD": 0}
        self.level_buttons = {}
        self.replay_button = pygame.Rect(330, 445, 240, 58)
        self.menu_button = pygame.Rect(350, 520, 200, 50)
        self.start_button = pygame.Rect(330, 475, 240, 62)
        self.login_button = pygame.Rect(255, 390, 185, 58)
        self.login_exit_button = pygame.Rect(460, 390, 185, 58)
        self.leaderboard_button = pygame.Rect(195, 455, 155, 48)
        self.switch_player_button = pygame.Rect(372, 455, 155, 48)
        self.exit_button = pygame.Rect(550, 455, 155, 48)
        self.back_button = pygame.Rect(350, 545, 200, 48)
        self.leaderboard_level_buttons = {
            "EASY": pygame.Rect(245, 165, 120, 38),
            "MEDIUM": pygame.Rect(390, 165, 120, 38),
            "HARD": pygame.Rect(535, 165, 120, 38),
        }
        self.music_button = pygame.Rect(680, 548, 48, 48)
        self.make_stars()

    def draw_music_button(self, mouse_pos):
        """Menggambar tombol musik berbentuk lingkaran dengan ikon not."""
        center = self.music_button.center
        hovered = self.music_button.collidepoint(mouse_pos)
        fill = PINK_DARK if self.music_on else PURPLE
        if hovered:
            fill = tuple(min(255, int(c * 1.12)) for c in fill)
        pygame.draw.circle(SCREEN, (229, 192, 211),
                           (center[0], center[1] + 4), 25)
        pygame.draw.circle(SCREEN, fill, center, 24)
        pygame.draw.circle(SCREEN, WHITE, center, 24, 2)

        # Ikon not musik sederhana (digambar langsung agar tidak perlu file ikon).
        pygame.draw.line(SCREEN, WHITE, (center[0] + 5, center[1] - 11),
                         (center[0] + 5, center[1] + 5), 3)
        pygame.draw.line(SCREEN, WHITE, (center[0] + 5, center[1] - 11),
                         (center[0] + 14, center[1] - 14), 3)
        pygame.draw.ellipse(SCREEN, WHITE,
                            (center[0] - 3, center[1] + 2, 10, 7))
        status = "ON" if self.music_on else "OFF"
        draw_text(SCREEN, status, get_font(12, True), INK,
                  (center[0], center[1] + 34))

    def toggle_music(self):
        self.music.toggle()
        self.music_on = self.music.enabled

    # ---------- DATA PEMAIN ----------
    def login_player(self):
        name = " ".join(self.name_input.strip().split())
        if not name:
            self.login_error = "Masukkan nama pemain terlebih dahulu."
            return
        if len(name) > 18:
            self.login_error = "Nama maksimal 18 karakter."
            return

        key = name.casefold()
        name = self.storage.register(name)
        self.players_data = self.storage.players
        self.player_name = name
        self.login_error = ""
        self.state = "menu"

    def switch_player(self):
        # Kembali ke halaman nama tanpa menghapus data skor pemain.
        self.name_input = ""
        self.login_error = ""
        self.player_name = ""
        self.keys.clear()
        self.state = "login"

    def save_player_score(self):
        if self.player_name:
            self.storage.update_score(self.player_name, self.level_key, self.score)

    def get_top_players(self):
        return self.storage.top_players(self.level_key)

    def draw_login(self, mouse_pos):
        draw_background()
        self.draw_decorations()
        rounded_rect(SCREEN, pygame.Rect(170, 90, 560, 470), WHITE, 30,
                     border=(255, 211, 230), border_width=3)
        draw_star(SCREEN, 245, 145, 17, GOLD)
        draw_star(SCREEN, 655, 165, 15, ROSE)
        draw_text(SCREEN, "DRILLDASH", FONT_TITLE, PINK_DARK,
                  (WIDTH // 2, 175), True)
        draw_text(SCREEN, "MASUKKAN NAMA PEMAIN", FONT_MED, PURPLE_DARK,
                  (WIDTH // 2, 255))
        draw_text(SCREEN, "Nama akan digunakan untuk menyimpan skor.", FONT_SMALL,
                  MUTED, (WIDTH // 2, 295))
        input_rect = pygame.Rect(255, 325, 390, 52)
        rounded_rect(SCREEN, input_rect, (255, 244, 249), 13,
                     border=PINK, border_width=2)
        shown_name = self.name_input if self.name_input else "Ketik nama di sini..."
        shown_color = INK if self.name_input else MUTED
        draw_text(SCREEN, shown_name, FONT, shown_color, input_rect.center)
        draw_button(self.login_button, "MASUK / DAFTAR", mouse_pos, PINK)
        draw_button(self.login_exit_button, "EXIT", mouse_pos, PURPLE)
        if getattr(self, "login_error", ""):
            draw_text(SCREEN, self.login_error, FONT_SMALL, RED, (WIDTH // 2, 475))
        draw_text(SCREEN, "Tekan ENTER untuk masuk", FONT_SMALL,
                  MUTED, (WIDTH // 2, 515))

    def draw_leaderboard(self, mouse_pos):
        draw_background()
        self.draw_decorations()
        rounded_rect(SCREEN, pygame.Rect(150, 35, 600, 580), WHITE, 30,
                     border=(255, 211, 230), border_width=3)
        draw_text(SCREEN, "TOP 5 " + LEVELS[self.level_key]["label"].upper(), FONT_TITLE, PINK_DARK,
                  (WIDTH // 2, 100), True)
        draw_text(SCREEN, "Peringkat berdasarkan skor terbaik tertinggi",
                  FONT_SMALL, MUTED, (WIDTH // 2, 150))
        for level, rect in self.leaderboard_level_buttons.items():
            active = level == self.level_key
            draw_button(
                rect, LEVELS[level]["label"], mouse_pos,
                PINK_DARK if active else PURPLE, FONT_SMALL
            )
        top_players = self.get_top_players()
        if not top_players:
            draw_text(SCREEN, "Belum ada skor yang tersimpan.", FONT,
                      MUTED, (WIDTH // 2, 285))
        else:
            for index, player in enumerate(top_players):
                y = 210 + index * 58
                row = pygame.Rect(205, y - 23, 490, 48)
                rounded_rect(SCREEN, row, (255, 244, 249), 12,
                             border=(255, 220, 236), border_width=1)
                rank_color = GOLD if index == 0 else PURPLE_DARK
                draw_text(SCREEN, f"{index + 1}.", FONT_MED, rank_color,
                          (235, y))
                draw_text(SCREEN, player.get("name", "Pemain"), FONT,
                          INK, (365, y))
                draw_text(SCREEN, str(player.get("best_scores", {}).get(self.level_key, 0)),
                          FONT_MED, PINK_DARK, (565, y))
        draw_button(self.back_button, "KEMBALI", mouse_pos, PURPLE)

    def make_stars(self):
        self.stars = []
        for _ in range(34):
            self.stars.append([
                random.randint(0, WIDTH),
                random.randint(0, HEIGHT),
                random.randint(2, 4),
                random.uniform(0.5, 1.5)
            ])

    def update_stars(self):
        for star in self.stars:
            star[1] += star[3] * 0.25
            if star[1] > HEIGHT:
                star[1] = 0
                star[0] = random.randint(0, WIDTH)

    def draw_decorations(self):
        for x, y, radius, _ in self.stars:
            pygame.draw.circle(SCREEN, (255, 255, 255), (int(x), int(y)), radius)

    # ---------- SOAL ----------
    def make_question(self):
        settings = LEVELS[self.level_key]
        limit = settings["max_number"]

        if self.level_key == "HARD":
            # Hard: setiap soal memakai tepat 2 operasi.
            # Perhitungan dibentuk bertahap agar hasil pembagian selalu bulat.
            operation_count = 2
            first = random.randint(6, 18)
            expression = str(first)
            result = first
            symbols = {"+": "+", "−": "−", "×": "×", "÷": "÷"}

            for _ in range(operation_count):
                possible_ops = ["+", "−", "×", "÷"]
                if result <= 0:
                    possible_ops.remove("−")
                if result > 150:
                    possible_ops = ["−", "÷"]
                op = random.choice(possible_ops)

                if op == "+":
                    number = random.randint(2, 15)
                    result += number
                elif op == "−":
                    number = random.randint(1, max(1, min(result, 15)))
                    result -= number
                elif op == "×":
                    number = random.randint(2, 5)
                    result *= number
                else:
                    divisors = [n for n in range(2, 10) if result % n == 0]
                    if not divisors:
                        # Jika tidak ada pembagi yang cocok, gunakan penjumlahan.
                        op = "+"
                        number = random.randint(2, 10)
                        result += number
                    else:
                        number = random.choice(divisors)
                        result //= number

                # Kurung bertingkat memastikan urutan hitung sama dengan prosesnya.
                expression = f"({expression} {symbols[op]} {number})"

            self.question = f"{expression} = ?"
            self.answer = result
        else:
            op = random.choice(settings["operations"])
            if op == "+":
                if self.level_key == "MEDIUM":
                    a = random.randint(20, limit)
                    b = random.randint(15, limit)
                else:
                    a = random.randint(2, limit)
                    b = random.randint(1, limit)
                answer = a + b
            elif op == "−":
                if self.level_key == "MEDIUM":
                    a = random.randint(40, 100)
                    b = random.randint(15, a - 1)
                else:
                    a = random.randint(5, limit + 20)
                    b = random.randint(1, a)
                answer = a - b
            elif op == "×":
                if self.level_key == "MEDIUM":
                    a = random.randint(3, 12)
                    b = random.randint(3, 10)
                else:
                    a = random.randint(2, 10)
                    b = random.randint(2, 10)
                answer = a * b
            else:
                answer = random.randint(2, 12)
                b = random.randint(2, 12)
                a = answer * b

            self.question = f"{a} {op} {b} = ?"
            self.answer = answer

        count = settings["choices"]
        values = {self.answer}
        spread = max(5, int(abs(self.answer) * (0.25 if self.level_key == "EASY" else 0.4)) + 4)

        while len(values) < count:
            candidate = self.answer + random.randint(-spread, spread)
            if candidate >= 0 and candidate != self.answer:
                values.add(candidate)

        choices = list(values)
        random.shuffle(choices)

        margin = 105
        usable_width = WIDTH - margin * 2
        lane_width = usable_width / count
        self.items = []
        for i, value in enumerate(choices):
            x = margin + lane_width * (i + 0.5)
            self.items.append({
                "x": x,
                "y": -random.randint(45, 160) - i * 38,
                "value": value,
                "color": random.choice(BUBBLE_COLORS),
                "radius": 34 if count <= 5 else 30,
                "caught": False,
            })
        self.round_number += 1

    def start_game(self, level_key):
        self.level_key = level_key
        settings = LEVELS[level_key]
        self.score = 0
        self.lives = settings["lives"]
        self.speed = settings["speed"]
        self.player_x = WIDTH // 2
        self.round_number = 0
        self.feedback = ""
        self.feedback_timer = 0
        self.make_question()
        self.state = "playing"

    # ---------- UPDATE GAME ----------
    def update_game(self):
        if self.state != "playing":
            return

        settings = LEVELS[self.level_key]
        move_speed = 7.5

        if pygame.K_LEFT in self.keys or pygame.K_a in self.keys:
            self.player_x -= move_speed
        if pygame.K_RIGHT in self.keys or pygame.K_d in self.keys:
            self.player_x += move_speed

        self.player_x = max(self.player_width // 2 + 8,
                            min(WIDTH - self.player_width // 2 - 8, self.player_x))

        correct_caught = False
        correct_missed = False

        for item in self.items:
            item["y"] += self.speed
            if item["caught"]:
                continue

            # Tabrakan sederhana antara lingkaran jawaban dan keranjang
            basket_top = self.player_y - 12
            if (item["y"] + item["radius"] >= basket_top
                    and item["y"] - item["radius"] <= self.player_y + 28
                    and abs(item["x"] - self.player_x) < self.player_width / 2 + item["radius"] * 0.45):
                item["caught"] = True
                if item["value"] == self.answer:
                    correct_caught = True
                else:
                    self.lives -= 1
                    self.feedback = "Belum tepat! Coba lebih teliti."
                    self.feedback_timer = 65

            if item["value"] == self.answer and item["y"] - item["radius"] > HEIGHT:
                correct_missed = True

        # Jika jawaban benar tertangkap, lanjut ke soal baru
        if correct_caught:
            self.score += 10
            self.feedback = "+10  Jawaban benar!"
            self.feedback_timer = 55
            self.speed = min(settings["speed"] + 2.2,
                             self.speed + (0.12 if self.level_key == "EASY" else 0.18))
            self.make_question()
            return

        # Jika jawaban benar terlewat, nyawa berkurang
        if correct_missed:
            self.lives -= 1
            self.feedback = "Jawaban terlewat!"
            self.feedback_timer = 65
            if self.lives > 0:
                self.make_question()

        # Hapus gelembung yang sudah keluar layar
        self.items = [item for item in self.items
                      if item["y"] - item["radius"] <= HEIGHT + 15 and not item["caught"]]

        if self.feedback_timer > 0:
            self.feedback_timer -= 1

        if self.lives <= 0:
            self.end_game()

    def end_game(self):
        self.state = "gameover"
        self.save_player_score()
        self.best_scores[self.level_key] = max(
            self.best_scores[self.level_key], self.score
        )

    # ---------- GAMBARAN LAYAR ----------
    def draw_header(self, title, subtitle=None):
        draw_text(SCREEN, title, FONT_TITLE, PINK_DARK, (WIDTH // 2, 82), True)
        if subtitle:
            draw_text(SCREEN, subtitle, FONT, MUTED, (WIDTH // 2, 133))

    def draw_menu(self, mouse_pos):
        draw_background()
        self.draw_decorations()
        # Kartu utama
        rounded_rect(SCREEN, pygame.Rect(145, 35, 610, 575), WHITE, 32,
                     border=(255, 211, 230), border_width=3)
        draw_star(SCREEN, 235, 110, 19, GOLD)
        draw_star(SCREEN, 670, 155, 15, ROSE)
        draw_text(SCREEN, "DRILL DASH", FONT_TITLE, PINK_DARK, (WIDTH // 2, 150), True)
        draw_text(SCREEN, "TANGKAP JAWABANNYA!", FONT_MED, PURPLE_DARK, (WIDTH // 2, 207))
        draw_text(SCREEN, f"Pemain: {self.player_name}", FONT_MED,
                  PURPLE_DARK, (WIDTH // 2, 250))
        draw_text(SCREEN, "Pilih tingkat kesulitan untuk mulai bermain", FONT,
                  MUTED, (WIDTH // 2, 282))

        card_y = 315
        card_w = 178
        gap = 18
        start_x = (WIDTH - (card_w * 3 + gap * 2)) // 2

        self.level_buttons = {}
        for index, key in enumerate(["EASY", "MEDIUM", "HARD"]):
            settings = LEVELS[key]
            rect = pygame.Rect(start_x + index * (card_w + gap), card_y, card_w, 126)
            self.level_buttons[key] = rect
            hovered = rect.collidepoint(mouse_pos)
            fill = (255, 244, 249) if not hovered else (255, 229, 240)
            rounded_rect(SCREEN, rect, fill, 20, border=settings["color"], border_width=3)
            draw_text(SCREEN, settings["label"].upper(), FONT_MED,
                      settings["color"], (rect.centerx, rect.y + 34))
            draw_text(SCREEN, f'{settings["choices"]} pilihan', FONT_SMALL,
                      INK, (rect.centerx, rect.y + 70))
            draw_text(SCREEN, f'{settings["lives"]} nyawa', FONT_SMALL,
                      MUTED, (rect.centerx, rect.y + 98))

        draw_button(self.leaderboard_button, "TOP 5", mouse_pos, PURPLE, FONT)
        draw_button(self.switch_player_button, "GANTI PEMAIN", mouse_pos, PINK, FONT_SMALL)
        draw_button(self.exit_button, "EXIT", mouse_pos, RED, FONT)
        draw_text(SCREEN, "Kontrol: ← → atau A / D untuk bergerak", FONT_SMALL,
                  PURPLE_DARK, (WIDTH // 2, 530))
        draw_text(SCREEN, "Tangkap angka yang menjadi jawaban dari soal!", FONT_SMALL,
                  MUTED, (WIDTH // 2, 560))
        draw_text(SCREEN, "P: jeda", FONT_SMALL,
                  MUTED, (WIDTH // 2 - 85, 585))
        draw_text(SCREEN, "Musik:", FONT_SMALL,
                  MUTED, (WIDTH // 2 + 18, 585))
        self.draw_music_button(mouse_pos)

    def draw_game(self, mouse_pos):
        draw_background()
        self.draw_decorations()

        # Panel informasi atas
        rounded_rect(SCREEN, pygame.Rect(24, 18, WIDTH - 48, 112), WHITE, 24,
                     border=(255, 213, 232), border_width=2)
        draw_text(SCREEN, f"SKOR  {self.score}", FONT_MED, PINK_DARK, (120, 49))
        draw_text(SCREEN, self.player_name, FONT_SMALL, MUTED, (120, 82))
        draw_text(SCREEN, f"LEVEL  {LEVELS[self.level_key]['label'].upper()}",
                  FONT_MED, PURPLE_DARK, (WIDTH - 155, 49))
        hearts = "♥ " * self.lives
        draw_text(SCREEN, f"NYAWA  {hearts}", FONT, RED, (WIDTH // 2, 49))
        draw_text(SCREEN, self.question, FONT_BIG, INK, (WIDTH // 2, 98))

        # Garis area bermain
        pygame.draw.line(SCREEN, (246, 204, 224), (35, 150), (WIDTH - 35, 150), 2)

        # Gelembung jawaban
        for item in self.items:
            x, y = int(item["x"]), int(item["y"])
            radius = item["radius"]
            pygame.draw.circle(SCREEN, (235, 205, 220), (x + 2, y + 5), radius)
            pygame.draw.circle(SCREEN, item["color"], (x, y), radius)
            pygame.draw.circle(SCREEN, WHITE, (x - radius // 3, y - radius // 3),
                               max(4, radius // 6))
            pygame.draw.circle(SCREEN, WHITE, (x, y), radius, 3)
            draw_text(SCREEN, str(item["value"]), FONT_MED, INK, (x, y + 2))

        # Keranjang
        basket_rect = pygame.Rect(
            int(self.player_x - self.player_width / 2),
            self.player_y,
            self.player_width,
            34
        )
        # Bibir keranjang dan badan
        pygame.draw.arc(SCREEN, PURPLE_DARK,
                        (basket_rect.x, basket_rect.y - 22,
                         basket_rect.width, 45), math.pi, 2 * math.pi, 5)
        rounded_rect(SCREEN, basket_rect, PINK, 9, border=PINK_DARK, border_width=3)
        draw_text(SCREEN, "CATCH!", get_font(15, True), WHITE,
                  (basket_rect.centerx, basket_rect.centery))

        if self.feedback_timer > 0 and self.feedback:
            color = GREEN if "benar" in self.feedback.lower() else RED
            draw_text(SCREEN, self.feedback, FONT_MED, color, (WIDTH // 2, 185))

        draw_text(SCREEN, "← → / A D untuk bergerak     •     P untuk jeda",
                  FONT_SMALL, MUTED, (WIDTH // 2, HEIGHT - 18))

    def draw_pause(self, mouse_pos):
        self.draw_game(mouse_pos)
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((80, 52, 82, 125))
        SCREEN.blit(overlay, (0, 0))
        rounded_rect(SCREEN, pygame.Rect(245, 220, 410, 220), WHITE, 28,
                     border=(255, 205, 226), border_width=3)
        draw_text(SCREEN, "PAUSED", FONT_TITLE, PINK_DARK, (WIDTH // 2, 285))
        draw_text(SCREEN, "Tekan P untuk melanjutkan", FONT,
                  MUTED, (WIDTH // 2, 375))
        draw_text(SCREEN, "ESC untuk kembali ke menu", FONT_SMALL,
                  MUTED, (WIDTH // 2, 395))

    def draw_gameover(self, mouse_pos):
        draw_background()
        self.draw_decorations()
        rounded_rect(SCREEN, pygame.Rect(180, 55, 540, 550), WHITE, 32,
                     border=(255, 207, 228), border_width=3)
        draw_star(SCREEN, 265, 130, 18, GOLD)
        draw_star(SCREEN, 645, 150, 15, ROSE)
        draw_text(SCREEN, "GAME OVER", FONT_TITLE, PINK_DARK, (WIDTH // 2, 170), True)
        draw_text(SCREEN, f"Pemain: {self.player_name}", FONT,
                  PURPLE_DARK, (WIDTH // 2, 235))
        draw_text(SCREEN, "Permainan selesai!", FONT_MED, PURPLE_DARK,
                  (WIDTH // 2, 270))
        draw_text(SCREEN, f"Skor akhir: {self.score}", FONT_BIG, INK,
                  (WIDTH // 2, 330))
        draw_text(SCREEN, f"Level: {LEVELS[self.level_key]['label']}",
                  FONT, MUTED, (WIDTH // 2, 355))
        draw_text(SCREEN, f"Rekor sesi level ini: {self.best_scores[self.level_key]}",
                  FONT_SMALL, MUTED, (WIDTH // 2, 410))
        draw_button(self.replay_button, "↻  PLAY AGAIN", mouse_pos, PINK)
        draw_button(self.menu_button, "PILIH LEVEL", mouse_pos, PURPLE)

    # ---------- INPUT ----------
    def handle_click(self, pos):
        if self.state == "login":
            if self.login_button.collidepoint(pos):
                self.login_player()
            elif self.login_exit_button.collidepoint(pos):
                pygame.quit()
                sys.exit()
            return

        if self.state == "leaderboard":
            for level, rect in self.leaderboard_level_buttons.items():
                if rect.collidepoint(pos):
                    self.level_key = level
                    return
            if self.back_button.collidepoint(pos):
                self.state = self.state_before_leaderboard
            return

        if self.state == "menu":
            if self.music_button.collidepoint(pos):
                self.toggle_music()
                return
            if self.leaderboard_button.collidepoint(pos):
                self.state_before_leaderboard = "menu"
                self.state = "leaderboard"
                return
            if self.switch_player_button.collidepoint(pos):
                self.switch_player()
                return
            if self.exit_button.collidepoint(pos):
                pygame.quit()
                sys.exit()
            for key, rect in self.level_buttons.items():
                if rect.collidepoint(pos):
                    self.start_game(key)
                    return

        elif self.state == "gameover":
            if self.replay_button.collidepoint(pos):
                self.start_game(self.level_key)
            elif self.menu_button.collidepoint(pos):
                self.state = "menu"

    def handle_keydown(self, event):
        if self.state == "login":
            if event.key == pygame.K_RETURN:
                self.login_player()
            elif event.key == pygame.K_BACKSPACE:
                self.name_input = self.name_input[:-1]
            elif event.unicode and event.unicode.isprintable():
                if len(self.name_input) < 18:
                    self.name_input += event.unicode
            return

        self.keys.add(event.key)

        if event.key == pygame.K_ESCAPE:
            if self.state in ("playing", "paused", "gameover"):
                if self.state == "paused" and self.music_available and self.music_on:
                    pygame.mixer.music.unpause()
                self.state = "menu"
            elif self.state == "menu":
                pygame.quit()
                sys.exit()

        if event.key == pygame.K_p:
            if self.state == "playing":
                self.state = "paused"
                if self.music_available and self.music_on:
                    pygame.mixer.music.pause()
            elif self.state == "paused":
                self.state = "playing"
                if self.music_available and self.music_on:
                    pygame.mixer.music.unpause()

        if event.key == pygame.K_m:
            self.toggle_music()

        if event.key == pygame.K_RETURN and self.state == "gameover":
            self.start_game(self.level_key)

    def handle_keyup(self, event):
        self.keys.discard(event.key)

    # ---------- MAIN LOOP ----------
    def run(self):
        running = True
        while running:
            CLOCK.tick(FPS)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle_keydown(event)
                elif event.type == pygame.KEYUP:
                    self.handle_keyup(event)
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_click(event.pos)

            self.update_stars()

            if self.state == "login":
                self.draw_login(mouse_pos)
            elif self.state == "leaderboard":
                self.draw_leaderboard(mouse_pos)
            elif self.state == "playing":
                self.update_game()
                self.draw_game(mouse_pos)
            elif self.state == "menu":
                self.draw_menu(mouse_pos)
            elif self.state == "paused":
                self.draw_pause(mouse_pos)
            elif self.state == "gameover":
                self.draw_gameover(mouse_pos)

            pygame.display.flip()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = DRILLDASH()
    game.run()
