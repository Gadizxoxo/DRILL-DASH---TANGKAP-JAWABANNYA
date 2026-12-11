"""Penyimpanan nama pemain dan skor terbaik per level."""
import json
from pathlib import Path
from settings import DATA_FILE

class PlayerStorage:
    def __init__(self, file_path=DATA_FILE):
        self.file_path = Path(file_path)
        self.players = self.load()

    def load(self):
        try:
            if self.file_path.exists():
                with self.file_path.open("r", encoding="utf-8") as file:
                    data = json.load(file)
                if isinstance(data, dict):
                    # Migrasi format lama: best_score + best_level menjadi skor per level.
                    for player in data.values():
                        if not isinstance(player, dict):
                            continue
                        if not isinstance(player.get("best_scores"), dict):
                            scores = {"EASY": 0, "MEDIUM": 0, "HARD": 0}
                            old_level = player.get("best_level")
                            old_score = player.get("best_score", 0)
                            if old_level in scores:
                                scores[old_level] = int(old_score or 0)
                            player["best_scores"] = scores
                    return data
        except (OSError, json.JSONDecodeError, TypeError, ValueError):
            pass
        return {}

    def save(self):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = self.file_path.with_suffix(".tmp")
        with temp_path.open("w", encoding="utf-8") as file:
            json.dump(self.players, file, ensure_ascii=False, indent=4)
        temp_path.replace(self.file_path)

    def register(self, name):
        key = name.casefold()
        if key not in self.players:
            self.players[key] = {
                "name": name,
                "best_scores": {"EASY": 0, "MEDIUM": 0, "HARD": 0},
            }
            self.save()
        return self.players[key].get("name", name)

    def update_score(self, name, level, score):
        key = name.casefold()
        if key not in self.players:
            self.register(name)
        player = self.players[key]
        scores = player.setdefault("best_scores", {"EASY": 0, "MEDIUM": 0, "HARD": 0})
        scores[level] = max(int(scores.get(level, 0) or 0), int(score))
        self.save()

    def top_players(self, level, limit=5):
        rows = []
        for player in self.players.values():
            scores = player.get("best_scores", {})
            score = int(scores.get(level, 0) or 0)
            if score > 0:
                rows.append({"name": player.get("name", "Pemain"), "best_scores": scores})
        rows.sort(key=lambda row: row["best_scores"].get(level, 0), reverse=True)
        return rows[:limit]
