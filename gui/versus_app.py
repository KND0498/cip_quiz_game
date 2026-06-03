import tkinter as tk

import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from gui.base_window import BaseSecondaryWindow
from managers.profile_manager import ProfileManager
from managers.question_manager import QuestionManager
from managers.score_manager import ScoreManager
from models.player import Player


class VersusApp(BaseSecondaryWindow):

    def __init__(self, parent_window, p1_alias, p2_alias, p1_id, p2_id):
        super().__init__(
            parent_window=parent_window,
            title="VERSUS MODE",
            geometry="600x600"
        )
        self.title_font = ("Press Start 2P", 16)

        prof_mgr = ProfileManager()

        self.p1 = Player(name=p1_alias, alias=p1_alias)
        self.p2 = Player(name=p2_alias, alias=p2_alias)

        self.p1_q_mgr = QuestionManager(prof_mgr.get_questions_path_for_player(p2_id))
        self.p2_q_mgr = QuestionManager(prof_mgr.get_questions_path_for_player(p1_id))

        self.score_manager = ScoreManager("data/scores.json")

        self.current_turn = self.p1
        self.current_q_mgr = self.p1_q_mgr
        self.current_question = None

        self.main_frame = ttk.Frame(self.window, padding=30)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self._build_ui()
        self.load_question()

    def _build_ui(self):
        self.status_frame = ttk.Frame(self.main_frame)
        self.status_frame.pack(fill=tk.X, pady=10)

        self.p1_label = ttk.Label(self.status_frame, text=f"{self.p1.alias}: 0", bootstyle=INFO)
        self.p1_label.pack(side=tk.LEFT)

        self.p2_label = ttk.Label(self.status_frame, text=f"{self.p2.alias}: 0", bootstyle=DANGER)
        self.p2_label.pack(side=tk.RIGHT)

        self.turn_label = ttk.Label(self.main_frame, text=f"TURNO DE: {self.current_turn.alias}", bootstyle=WARNING)
        self.turn_label.pack(pady=10)

        self.question_label = ttk.Label(self.main_frame, text="", font=self.title_font, wraplength=500,
                                        justify=tk.CENTER)
        self.question_label.pack(pady=30)

        self.options_frame = ttk.Frame(self.main_frame)
        self.options_frame.pack(fill=tk.X, pady=10)

        self.option_buttons = []
        for _ in range(4):
            btn = ttk.Button(self.options_frame, text="", bootstyle=(PRIMARY, OUTLINE))
            self.option_buttons.append(btn)

        ttk.Button(self.main_frame, text="TERMINAR PARTIDA", bootstyle=(WARNING, OUTLINE), command=self.end_game).pack(
            side=tk.BOTTOM, pady=20)

    def load_question(self):
        self.current_question = self.current_q_mgr.get_random_question()

        if not self.current_question:
            self.end_game()
            return

        self.turn_label.config(text=f"TURNO DE: {self.current_turn.alias}")
        self.question_label.config(text=self.current_question.get("question", ""))

        for btn in self.option_buttons:
            btn.pack_forget()

        options = self.current_question.get("options", [])
        for index, option in enumerate(options):
            if index < len(self.option_buttons):
                self.option_buttons[index].config(
                    text=option.upper(),
                    state="normal",
                    command=lambda opt=option: self.check_answer(opt)
                )
                self.option_buttons[index].pack(fill=tk.X, pady=5)

    def check_answer(self, selected_option):
        correct = self.current_q_mgr.check_answer(self.current_question, selected_option)

        if correct:
            self.current_turn.add_score()
            self.update_scores()

        self.switch_turn()
        self.load_question()

    def switch_turn(self):
        if self.current_turn == self.p1:
            self.current_turn = self.p2
            self.current_q_mgr = self.p2_q_mgr
        else:
            self.current_turn = self.p1
            self.current_q_mgr = self.p1_q_mgr

    def update_scores(self):
        self.p1_label.config(text=f"{self.p1.alias}: {self.p1.score}")
        self.p2_label.config(text=f"{self.p2.alias}: {self.p2.score}")

    def end_game(self):
        self.score_manager.save_score(self.p1, mode="Versus", opponent=self.p2.alias)
        self.score_manager.save_score(self.p2, mode="Versus", opponent=self.p1.alias)

        winner = self.p1.alias if self.p1.score > self.p2.score else self.p2.alias
        if self.p1.score == self.p2.score:
            winner = "EMPATE"

        self.question_label.config(text=f"GAME OVER\n\nGANADOR: {winner}", bootstyle=SUCCESS)
        for btn in self.option_buttons:
            btn.pack_forget()
