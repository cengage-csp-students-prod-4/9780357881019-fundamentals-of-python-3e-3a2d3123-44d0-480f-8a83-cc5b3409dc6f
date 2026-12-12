
import random


class Doctor:
    def __init__(self):
        self.hedges = (
            "And what do you think about this?",
            "I would like to hear more about that.",
            "Go on."
        )

        self.qualifiers = (
            "You seem to think that ",
            "Did I just hear you say that ",
            "Why do you believe that "
        )

        self.replacements = {
            "i": "you",
            "me": "you",
            "my": "your",
            "we": "you",
            "us": "you",
            "mine": "yours",
            "am": "are"
        }

    def greeting(self):
        return "Hello, how can I help you today?"

    def farewell(self):
        return "Have a nice day!"

    def changePerson(self, sentence):
        words = sentence.split()
        replyWords = []

        for word in words:
            replyWords.append(self.replacements.get(word.lower(), word))

        return " ".join(replyWords)

    def reply(self, sentence):
        if random.randint(1, 4) == 1:
            return random.choice(self.hedges)
        else:
            return random.choice(self.qualifiers) + self.changePerson(sentence) + "?"


def main():
    doctor = Doctor()
    print(doctor.greeting())

    while True:
        sentence = input("> ")

        if sentence.lower() == "quit":
            print(doctor.farewell())
            break

        print(doctor.reply(sentence))


if __name__ == "__main__":
    main()
