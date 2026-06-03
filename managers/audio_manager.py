import os

import pygame


class AudioManager:
    _instance = None

    def __new__(cls):
        # Singleton implementation to prevent the mixer from being initialized multiple times
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_manager()
        return cls._instance

    def _init_manager(self):
        # Initialize only the audio module, not the entire Pygame library
        pygame.mixer.init()

        self.music_dir = os.path.join("ui", "audio", "music")
        self.sfx_dir = os.path.join("ui", "audio", "sfx")

        # Dictionary for searching for sounds in memory
        self.sounds = {}

    def play_music(self, filename, loop=-1):
        path = os.path.join(self.music_dir, filename)
        if os.path.exists(path):
            pygame.mixer.music.load(path)
            pygame.mixer.music.play(loop)

    def stop_music(self):
        pygame.mixer.music.stop()

    def play_sfx(self, filename):
        if filename not in self.sounds:
            path = os.path.join(self.sfx_dir, filename)
            if os.path.exists(path):
                self.sounds[filename] = pygame.mixer.Sound(path)
            else:
                return

        self.sounds[filename].play()
