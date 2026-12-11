# Math Drop / DrillDash

## Menjalankan game
1. Pastikan Python sudah terpasang.
2. Buka terminal di folder proyek.
3. Pasang Pygame Community Edition:

   ```bash
   python -m pip install pygame-ce
   ```

4. Jalankan:

   ```bash
   python game.py
   ```

## Struktur file
- `game.py`: alur permainan, menu, level, input, dan leaderboard.
- `settings.py`: konfigurasi, warna, level, layar, dan font.
- `visuals.py`: fungsi untuk menggambar latar, teks, tombol, dan bintang.
- `storage.py`: penyimpanan pemain dan skor terbaik Easy/Medium/Hard.
- `music.py`: pengelolaan musik latar.

File `math_drop_players.json` dibuat otomatis setelah pemain didaftarkan.
Letakkan file musik MP3 yang kamu punya izin untuk gunakan di folder yang sama
dengan `game.py`, dengan nama file yang ditetapkan di `music.py`.
Jika file musik tidak ada, game tetap bisa dijalankan tanpa musik.

Jangan unggah file musik berhak cipta ke GitHub kecuali kamu memiliki izin/lisensinya.
