
import random


class Doctor:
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
            "i": "you",
            "me": "you",
            "my": "your",
            "we": "you",
            "us": "you",
            "mine": "yours"
        }

    def greeting(self):
        return "Good morning, I hope you are well today.\nWhat can I do for you?"

    def signoff(self):
        return "Have a nice day!"

    def changePerson(self, sentence):
        words = sentence.split()
        replyWords = []

        for word in words:
            replyWords.append(self.replacements.get(word.lower(), word))

        return " ".join(replyWords)

    def reply(self, sentence):
        probability = random.randint(1, 4)

        if probability == 1:
            return random.choice(self.hedges)
        else:
            return random.choice(self.qualifiers) + self.changePerson(sentence)


def main():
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
