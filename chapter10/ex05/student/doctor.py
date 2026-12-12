
"""
Program: doctor.py

This program uses a Doctor class to respond to
a patient's statements.
"""

import random


class Doctor:
    """Provides a greeting, replies, and a signoff."""

    def __init__(self):
        self.hedges = (
            "Please tell me more.",
            "Many of my patients tell me the same thing.",
            "Please continue."
        )

        self.qualifiers = (
            "Why do you say that ",
            "You seem to think that ",
            "Can you explain why "
        )

        self.replacements = {
            "I": "you",
            "me": "you",
            "my": "your",
            "we": "you",
            "us": "you",
            "mine": "yours"
        }

    def greeting(self):
        """Returns the doctor's greeting."""
        return "Good morning, I hope you are well today.\nWhat can I do for you?"

    def signoff(self):
        """Returns the goodbye message."""
        return "Have a nice day!"

    def reply(self, sentence):
        """Returns a response to the patient's statement."""
        if random.randint(1, 4) == 1:
            return random.choice(self.hedges)

        return random.choice(self.qualifiers) + self.changePerson(sentence)

    def changePerson(self, sentence):
        """Changes first-person pronouns to second person."""
        words = sentence.split()
        newWords = []

        for word in words:
            newWords.append(self.replacements.get(word, word))

        return " ".join(newWords)


def main():
    """Handles the conversation with the patient."""
    doctor = Doctor()

    print(doctor.greeting())

    while True:
        sentence = input("\n>> ")

        if sentence.upper() == "QUIT":
            print(doctor.signoff())
            break

        print(doctor.reply(sentence))


if __name__ == "__main__":
    main()
