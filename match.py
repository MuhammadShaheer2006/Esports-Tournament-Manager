"""Match classes for the esports tournament program."""


class Match:
    """A match between two teams"""

    def __init__(self, team1, team2, score1=0, score2=0, played=False):
        """Creates a match using the names of the two teams"""
        self.team1 = team1
        self.team2 = team2
        self.score1 = score1
        self.score2 = score2
        self.played = played

    def set_result(self, score1, score2):
        """Save the final score of the match"""
        if score1 < 0 or score2 < 0:
            raise ValueError("Scores cannot be negative.")
        if score1 == score2:
            raise ValueError("A match cannot end in a draw.")
        self.score1 = score1
        self.score2 = score2
        self.played = True

    def get_winner(self):
        """Return the name of the team that won the match"""
        if self.score1 > self.score2:
            return self.team1
        return self.team2

    def get_loser(self):
        """Return the name of the team that lost the match"""
        if self.score1 > self.score2:
            return self.team2
        return self.team1

    def get_info(self):
        """Return a short text about the match"""
        if self.played:
            return f"{self.team1} {self.score1} - {self.score2} {self.team2}"
        return f"{self.team1} vs {self.team2} (not played yet)"

    def to_list(self):
        """Return the match as a list for the CSV file"""
        played = "yes" if self.played else "no"
        return [self.team1, self.team2, self.score1, self.score2, played]