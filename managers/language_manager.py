import json
import os


class LanguageManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_manager()
        return cls._instance

    def _init_manager(self):
        self.config_file = "data/config.json"
        self.locales_dir = "data/locales"
        self.current_lang = "es"
        self.translations = {}

        self._ensure_directories()
        self._load_config()
        self.load_language(self.current_lang)

    def _ensure_directories(self):
        if not os.path.exists(self.locales_dir):
            os.makedirs(self.locales_dir)

    def _load_config(self):
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.current_lang = data.get("language", "es")
            except json.JSONDecodeError:
                pass

    def save_config(self, lang_code):
        self.current_lang = lang_code
        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump({"language": self.current_lang}, f)
        self.load_language(self.current_lang)

    def load_language(self, lang_code):
        path = os.path.join(self.locales_dir, f"{lang_code}.json")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                self.translations = json.load(f)
        else:
            self.translations = {}

    def get(self, key):
        return self.translations.get(key, key)
