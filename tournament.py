"""Tournament class: manages teams, matches and standings"""

import pandas as pd

from match import Match
from team import Team


class Tournament:
    """An esports tournament with teams and matches"""

    def __init__(self, name):
        """Create an empty tournament"""
        self.name = name
        self.teams = []
        self.matches = []

    def add_team(self, name):
        """Add a new team and return it"""
        if name == "":
            raise ValueError("Team name cannot be empty.")
        if self.find_team(name) is not None:
            raise ValueError("That team already exists.")
        team = Team(name)
        self.teams.append(team)
        return team

    def find_team(self, name):
        """Return the team with this name, or None"""
        for team in self.teams:
            if team.name.lower() == name.lower():
                return team
        return None

    def match_exists(self, name1, name2):
        """Check if two teams already have a match."""
        for match in self.matches:
            same_order = match.team1 == name1 and match.team2 == name2
            reverse_order = match.team1 == name2 and match.team2 == name1
            if same_order or reverse_order:
                return True
        return False

    def create_matches(self):
        """Create a match for every pair of teams that has none yet."""
        if len(self.teams) < 2:
            raise ValueError("You need at least two teams.")
        created = 0
        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):
                name1 = self.teams[i].name
                name2 = self.teams[j].name
                if not self.match_exists(name1, name2):
                    self.matches.append(Match(name1, name2))
                    created += 1
        if created == 0:
            raise ValueError("All possible matches already exist.")
        return created

    def record_result(self, number, score1, score2):
        """Save the result of match number 'number' (starting at 1)"""
        if number < 1 or number > len(self.matches):
            raise ValueError("There is no match with that number.")
        match = self.matches[number - 1]
        if match.played:
            raise ValueError("That match was already played.")
        match.set_result(score1, score2)
        self.find_team(match.get_winner()).add_win()
        self.find_team(match.get_loser()).add_loss()

    def get_standings(self):
        """Return the standings as a pandas table, best team first"""
        rows = []
        for team in self.teams:
            rows.append({
                "Team": team.name,
                "Wins": team.wins,
                "Losses": team.losses,
                "Points": team.get_points(),
            })
        table = pd.DataFrame(rows)
        return table.sort_values("Points", ascending=False)