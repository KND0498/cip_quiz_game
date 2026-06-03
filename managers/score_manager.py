import json
import os
from datetime import datetime


class ScoreManager:

    def __init__(self, file_path):
        self.file_path = file_path

    def load_scores(self):
        if not os.path.exists(self.file_path):
            return []
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                content = file.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except json.JSONDecodeError:
            return []

    def save_score(self, player, mode="Arcade", opponent=None):
        scores = self.load_scores()

        score_data = {
            "name": getattr(player, "alias", player.name),
            "score": player.score,
            "mode": mode,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        if opponent:
            score_data["opponent"] = opponent

        scores.append(score_data)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(scores, file, indent=4, ensure_ascii=False)
