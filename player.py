"""Player class for the esports tournament program"""


class Player:
    """A player with a nickname, a role and a kill count"""

    def __init__(self, nickname, role, kills=0):
        """Create a new player"""
        self.nickname = nickname
        self.role = role
        self.kills = kills

    def add_kills(self, amount):
        """Add kills to the player's total"""
        if amount < 0:
            raise ValueError("Kills cannot be negative.")
        self.kills += amount

    def change_role(self, new_role):
        """Change the player's role"""
        self.role = new_role

    def get_info(self):
        """Return a short text about the player"""
        return f"{self.nickname} ({self.role}) - {self.kills} kills"

    def to_list(self, team_name):
        """Return the player as a list for the CSV file"""
        return [team_name, self.nickname, self.role, self.kills]