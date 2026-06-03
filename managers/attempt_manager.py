class AttemptManager:

    def __init__(self, max_attempts=3):

        self.max_attempts = max_attempts
        self.remaining_attempts = max_attempts

    def lose_attempt(self):

        if self.remaining_attempts > 0:
            self.remaining_attempts -= 1

    def has_attempts_left(self):
        return self.remaining_attempts > 0

    def reset_attempts(self):
        self.remaining_attempts = self.max_attempts