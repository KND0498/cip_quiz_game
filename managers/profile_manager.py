import json
import os
import uuid


class ProfileManager:

    def __init__(self):
        self.profiles_file = "data/players/profiles.json"
        self.players_dir = "data/players"
        self._ensure_directories()

    def _ensure_directories(self):
        if not os.path.exists(self.players_dir):
            os.makedirs(self.players_dir)
        if not os.path.exists(self.profiles_file):
            with open(self.profiles_file, "w", encoding="utf-8") as f:
                json.dump([], f)

    def load_profiles(self):
        try:
            with open(self.profiles_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def save_profile(self, name, alias, image_path=""):
        profiles = self.load_profiles()

        if any(p.get("alias").lower() == alias.lower() for p in profiles):
            raise ValueError("El alias ya se encuentra en uso.")

        player_id = str(uuid.uuid4())

        profiles.append({
            "id": player_id,
            "name": name,
            "alias": alias,
            "image_path": image_path
        })

        with open(self.profiles_file, "w", encoding="utf-8") as f:
            json.dump(profiles, f, indent=4, ensure_ascii=False)

        return player_id

    def get_questions_path_for_player(self, player_id):
        return os.path.join(self.players_dir, f"questions_by_{player_id}.json")