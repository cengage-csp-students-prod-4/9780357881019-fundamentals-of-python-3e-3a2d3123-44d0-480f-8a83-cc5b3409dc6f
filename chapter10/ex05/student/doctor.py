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
            "I": "you",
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

    def reply(self, sentence):
        if random.randint(1, 4) == 1:
            return random.choice(self.hedges)
        else:
            return random.choice(self.qualifiers) + self.changePerson(sentence)

    def changePerson(self, sentence):
        words = sentence.split()
        replyWords = []

        for word in words:
            replyWords.append(self.replacements.get(word, word))

        return " ".join(replyWords)

    def getGreeting(self):
        return self.greeting()

    def getSignoff(self):
        return self.signoff()

    def getReply(self, sentence):
        return self.reply(sentence)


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
