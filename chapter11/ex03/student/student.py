"""Student test scores used by the case-study view."""
import stats


class Student:
    def __init__(self, name, numberOfScores):
        self.name = name
        self.scores = [0] * numberOfScores

    def getName(self):
        return self.name

    def getScores(self):
        return self.scores.copy()

    def getMean(self):
        return stats.mean(self.scores) if self.scores else 0

    def getMedian(self):
        return stats.median(self.scores) if self.scores else 0

    def getMode(self):
        return stats.mode(self.scores) if self.scores else 0

    def getStd(self):
        return stats.std(self.scores) if self.scores else 0

    def deleteScore(self, position):
        if 1 <= position <= len(self.scores):
            self.scores.pop(position - 1)

    def __str__(self):
        return "\n".join(f"{position}: {score}" for position, score in enumerate(self.scores, 1))
