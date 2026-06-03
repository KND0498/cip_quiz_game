import json
import os
import random


class QuestionManager:
    def __init__(self, file_path):
        self.file_path = file_path
        self.questions = self.load_questions()

    def load_questions(self):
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

    def save_questions(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.questions, file, indent=4, ensure_ascii=False)

    def add_custom_question(self, question, options, answer, author, q_type="multiple"):
        if q_type == "boolean":
            options = ["Verdadero", "Falso"]

        if not question or len(options) < 2 or not answer:
            raise ValueError("Datos de pregunta invalidos")

        if answer not in options:
            raise ValueError("La respuesta debe ser una de las opciones brindadas")

        new_question = {
            "question": question,
            "options": options,
            "answer": answer,
            "author": author,
            "type": q_type
        }

        self.questions.append(new_question)
        self.save_questions()

    def get_random_question(self):
        if not self.questions:
            return None
        return random.choice(self.questions)

    def check_answer(self, question_data, selected_option):
        return question_data.get("answer") == selected_option
