import tkinter as tk
from tkinter import messagebox

import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from gui.base_window import BaseSecondaryWindow
from managers.language_manager import LanguageManager
from managers.profile_manager import ProfileManager
from managers.question_manager import QuestionManager


class QuestionCreator(BaseSecondaryWindow):
    question_type_multiple = ""
    question_type_boolean = ""

    def __init__(self, parent_window):
        lang = LanguageManager()
        question_type_multiple = lang.get("question_type_multiple")
        question_type_boolean = lang.get("question_type_boolean")

        super().__init__(
            parent_window=parent_window,
            title=lang.get("title_question_maker") or "CREADOR DE PREGUNTAS - ARCADE MODE",
            geometry="550x800"
        )

        self.profile_manager = ProfileManager()
        profiles_data = self.profile_manager.load_profiles()

        self.profiles_aliases = [p.get("alias") for p in profiles_data]
        self.alias_to_id = {p.get("alias"): p.get("id") for p in profiles_data}

        self.main_frame = ttk.Frame(self.window, padding=30)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self._build_ui()

    def _build_ui(self):
        self._build_config_section()
        self._build_question_section()
        self._build_options_section()
        self._build_answer_section()
        self._build_actions()
        self.update_ui()

    def _build_config_section(self):
        setting_lbl = self.lang.get("lbl_setting") or "CONFIGURACIÓN"
        self.config_frame = ttk.Labelframe(self.main_frame, text=" " + setting_lbl + " ", padding=15)
        self.config_frame.pack(fill=tk.X, pady=5)

        # Sub-containers for managing dynamic packaging
        self.f_mode = ttk.Frame(self.config_frame)
        self.f_mode.pack(fill=tk.X)
        self.f_profile = ttk.Frame(self.config_frame)
        self.f_type = ttk.Frame(self.config_frame)
        self.f_type.pack(fill=tk.X)
        self.f_auth = ttk.Frame(self.config_frame)
        self.f_auth.pack(fill=tk.X)

        game_mode = self.lang.get("lbl_game_mode") or "MODO DE JUEGO:"
        player_1_lbl = self.lang.get("lbl_player_1") or "Arcade (1 Jugador)"
        player_2_lbl = self.lang.get("lbl_player_2") or "Versus (2 Jugadores)"

        ttk.Label(self.f_mode, text=game_mode).pack(anchor=tk.W)
        self.mode_var = tk.StringVar(value=player_1_lbl)
        self.mode_cb = ttk.Combobox(
            self.f_mode,
            textvariable=self.mode_var,
            values=[player_1_lbl, player_2_lbl],
            state="readonly"
        )
        self.mode_cb.pack(fill=tk.X, pady=(0, 15))
        self.mode_cb.bind("<<ComboboxSelected>>", self._toggle_mode_ui)

        select_profile_lbl = self.lang.get("lbl_select_profile") or "SELECCIONA TU PERFIL (CREADOR):"
        ttk.Label(self.f_profile, text=select_profile_lbl).pack(anchor=tk.W)
        self.profile_var = tk.StringVar()
        self.profile_cb = ttk.Combobox(
            self.f_profile,
            textvariable=self.profile_var,
            values=self.profiles_aliases,
            state="readonly"
        )
        self.profile_cb.pack(fill=tk.X, pady=(0, 15))
        self.profile_cb.bind("<<ComboboxSelected>>", self._auto_fill_author)

        question_type_lbl = self.lang.get("lbl_question_type") or "TIPO DE PREGUNTA:"
        ttk.Label(self.f_type, text=question_type_lbl).pack(anchor=tk.W)
        self.type_var = tk.StringVar(value=self.question_type_multiple)
        self.type_cb = ttk.Combobox(
            self.f_type,
            textvariable=self.type_var,
            values=[self.question_type_multiple, self.question_type_boolean],
            state="readonly"
        )
        self.type_cb.pack(fill=tk.X, pady=(0, 15))
        self.type_cb.bind("<<ComboboxSelected>>", self.update_ui)

        author = self.lang.get("lbl_author") or "AUTOR:"
        ttk.Label(self.f_auth, text=author).pack(anchor=tk.W)
        self.auth_entry = ttk.Entry(self.f_auth)
        self.auth_entry.pack(fill=tk.X)

        self._toggle_mode_ui()

    def _toggle_mode_ui(self, event=None):
        if self.mode_var.get() == self.lang.get("lbl_player_2"):
            self.f_profile.pack(fill=tk.X, after=self.f_mode)
            self.auth_entry.config(state="readonly")
        else:
            self.f_profile.pack_forget()
            self.profile_var.set("")
            self.auth_entry.config(state=tk.NORMAL)
            self.auth_entry.delete(0, tk.END)

    def _auto_fill_author(self, event=None):
        selected = self.profile_var.get()
        self.auth_entry.config(state=tk.NORMAL)
        self.auth_entry.delete(0, tk.END)
        self.auth_entry.insert(0, selected)
        self.auth_entry.config(state="readonly")

    def _build_question_section(self):
        question_lbl = self.lang.get("lbl_question") or "PREGUNTA"
        frame = ttk.Labelframe(self.main_frame, text=" " + question_lbl + " ", padding=15)
        frame.pack(fill=tk.X, pady=5)
        self.q_entry = ttk.Entry(frame)
        self.q_entry.pack(fill=tk.X)

    def _build_options_section(self):
        options_lbl = self.lang.get("lbl_options") or " OPCIONES (2 A 4) "
        add_option_btn = self.lang.get("btn_add_option") or "+ AÑADIR OPCIÓN"
        remove_option_btn = self.lang.get("btn_remove_option") or "- QUITAR OPCIÓN"
        self.opt_frame = ttk.Labelframe(self.main_frame, text=" " + options_lbl + " ", padding=15)
        self.entries_frame = ttk.Frame(self.opt_frame)
        self.entries_frame.pack(fill=tk.X)
        self.opt_entries = []

        for _ in range(2):
            self._add_entry_widget()

        self.ctrl_frame = ttk.Frame(self.opt_frame)
        self.ctrl_frame.pack(fill=tk.X, pady=(10, 0))

        self.btn_add_opt = ttk.Button(self.ctrl_frame, text=add_option_btn, bootstyle=(SUCCESS, OUTLINE),
                                      command=self._add_option)
        self.btn_add_opt.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 2))

        self.btn_rem_opt = ttk.Button(self.ctrl_frame, text=remove_option_btn, bootstyle=(WARNING, OUTLINE),
                                      command=self._remove_option, state=tk.DISABLED)
        self.btn_rem_opt.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(2, 0))

    def _add_entry_widget(self):
        entry = ttk.Entry(self.entries_frame)
        entry.pack(fill=tk.X, pady=3)
        self.opt_entries.append(entry)

    def _add_option(self):
        if len(self.opt_entries) < 4:
            self._add_entry_widget()
        self._update_opt_buttons()

    def _remove_option(self):
        if len(self.opt_entries) > 2:
            entry = self.opt_entries.pop()
            entry.destroy()
        self._update_opt_buttons()

    def _update_opt_buttons(self):
        self.btn_add_opt.config(state=tk.NORMAL if len(self.opt_entries) < 4 else tk.DISABLED)
        self.btn_rem_opt.config(state=tk.NORMAL if len(self.opt_entries) > 2 else tk.DISABLED)

    def _build_answer_section(self):
        correct_answer_lbl = self.lang.get("lbl_correct_answer") or "RESPUESTA CORRECTA"
        self.ans_frame = ttk.Labelframe(self.main_frame, text=" " + correct_answer_lbl + " ", padding=15)
        self.ans_frame.pack(fill=tk.X, pady=5)
        self.ans_entry_multiple = ttk.Entry(self.ans_frame)
        self.ans_combo_boolean = ttk.Combobox(self.ans_frame, values=["Verdadero", "Falso"], state="readonly")

    def _build_actions(self):
        frame = ttk.Frame(self.main_frame)
        frame.pack(fill=tk.X, pady=15)

        save_btn = self.lang.get("btn_save") or "GUARDAR"
        ttk.Button(
            frame,
            text=save_btn,
            bootstyle=(SUCCESS, OUTLINE),
            command=self.save_question
        ).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5), ipady=10)

        back_btn = self.lang.get("btn_back") or "VOLVER"
        ttk.Button(
            frame,
            text=back_btn,
            bootstyle=(DANGER, OUTLINE),
            command=self.go_back
        ).pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(5, 0), ipady=10)

    def update_ui(self, event=None):
        q_type = self.type_var.get()
        if q_type == self.question_type_multiple:
            self.ans_combo_boolean.pack_forget()
            self.opt_frame.pack(before=self.ans_frame, fill=tk.X, pady=5)
            self.ans_entry_multiple.pack(fill=tk.X)
        else:
            self.opt_frame.pack_forget()
            self.ans_entry_multiple.pack_forget()
            self.ans_combo_boolean.pack(fill=tk.X)

    def _get_active_answer(self, q_type):
        if q_type == self.question_type_multiple:
            return self.ans_entry_multiple.get().strip()
        return self.ans_combo_boolean.get().strip()

    def _validate_inputs(self, question, answer, author, q_type, options, mode, profile):
        if not question or not answer:
            messagebox.showerror(
                self.lang.get("msg_syntax_error") or "ERROR DE SINTAXIS",
                self.lang.get("msg_complete_question_answer") or "Complete la pregunta y la respuesta."
            )
            return False

        if mode == "Versus (2 Players)" and not profile:
            messagebox.showerror(
                self.lang.get("msg_error") or "ERROR",
                self.lang.get("msg_select_profile") or "Debe seleccionar su perfil de jugador."
            )
            return False

        if not author:
            messagebox.showerror(
                self.lang.get("msg_error") or "ERROR",
                self.lang.get("msg_specify_author") or "Especifique el autor de la pregunta."
            )
            return False

        if q_type == self.question_type_multiple:
            if len(options) < 2:
                messagebox.showerror(
                    self.lang.get("msg_error") or "ERROR",
                    self.lang.get("msg_min_options") or "Ingrese al menos 2 opciones válidas."
                )
                return False
            if answer not in options:
                messagebox.showerror(
                    self.lang.get("msg_fatal_error") or "FATAL ERROR",
                    self.lang.get("msg_answer_not_match") or "La respuesta no coincide con las opciones."
                )
                return False

        return True

    def save_question(self):
        mode = self.mode_var.get()
        profile = self.profile_var.get()
        q_type = self.type_var.get()
        question = self.q_entry.get().strip()
        answer = self._get_active_answer(q_type)

        author = self.auth_entry.get().strip()

        if q_type == self.question_type_multiple:
            options = [e.get().strip() for e in self.opt_entries if e.get().strip()]
        else:
            true_value = self.lang.get("lbl_true")
            false_value = self.lang.get("lbl_false")
            options = [true_value, false_value]

        if not self._validate_inputs(question, answer, author, q_type, options, mode, profile):
            return

        if mode == self.lang.get("lbl_player_1"):
            file_path = "data/questions.json"
        else:
            player_id = self.alias_to_id.get(profile)
            file_path = self.profile_manager.get_questions_path_for_player(player_id)

        q_manager = QuestionManager(file_path)

        try:
            q_manager.add_custom_question(
                question=question,
                options=options,
                answer=answer,
                author=author,
                q_type=q_type
            )
            messagebox.showinfo(
                self.lang.get("msg_level_up") or "LEVEL UP",
                self.lang.get("msg_question_saved") or "Pregunta almacenada."
            )
            self.clear_fields()

        except Exception as e:
            messagebox.showerror(
                self.lang.get("msg_system_failure") or "SYSTEM FAILURE",
                f"{self.lang.get('msg_save_failed') or 'Fallo al guardar:'} {e}"
            )

    def clear_fields(self):
        self.type_cb.set(self.question_type_multiple)
        self.q_entry.delete(0, tk.END)
        self.ans_entry_multiple.delete(0, tk.END)
        self.ans_combo_boolean.set("")

        if self.mode_var.get() == self.lang.get("lbl_player_1"):
            self.auth_entry.delete(0, tk.END)

        while len(self.opt_entries) > 2:
            self._remove_option()

        for entry in self.opt_entries:
            entry.delete(0, tk.END)

        self.update_ui()
