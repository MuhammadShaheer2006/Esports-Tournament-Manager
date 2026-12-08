"""Team class for the esports tournament program"""


class Team:
    """A team with a list of players and a win/loss record"""

    def __init__(self, name):
        """Create a team with no players and no results"""
        self.name = name
        self.players = []
        self.wins = 0
        self.losses = 0

    def add_player(self, player):
        """Add a player to the team, limit is 5 players per team"""
        if len(self.players) >= 5:
            raise ValueError("A team can only have 5 players.")
        self.players.append(player)

    def find_player(self, nickname):
        """Return the player with this nickname, or None"""
        for player in self.players:
            if player.nickname.lower() == nickname.lower():
                return player
        return None

    def add_win(self):
        """Add one win to the record"""
        self.wins += 1

    def add_loss(self):
        """Add one loss to the record"""
        self.losses += 1

    def get_points(self):
        """Return the points of the team (3 per win)"""
        return self.wins * 3