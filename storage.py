"""Saving and loading the tournament data with CSV files"""

import csv
import os

from match import Match
from player import Player
from tournament import Tournament

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
TEAMS_FILE = os.path.join(FOLDER, "teams.csv")
PLAYERS_FILE = os.path.join(FOLDER, "players.csv")
MATCHES_FILE = os.path.join(FOLDER, "matches.csv")


def read_rows(path):
    """Read a CSV file formatand return its rows without the header"""
    with open(path, newline="") as file:
        reader = csv.reader(file)
        next(reader)
        return list(reader)


def save_data(tournament):
    """Save teams, players and matches to CSV files"""
    os.makedirs(FOLDER, exist_ok=True)

    with open(TEAMS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "wins", "losses"])
        for team in tournament.teams:
            writer.writerow([team.name, team.wins, team.losses])

    with open(PLAYERS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["team", "nickname", "role", "kills"])
        for team in tournament.teams:
            for player in team.players:
                writer.writerow(player.to_list(team.name))

    with open(MATCHES_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["team1", "team2", "score1", "score2", "played"])
        for match in tournament.matches:
            writer.writerow(match.to_list())


def load_data(name):
    """Load a tournament from CSV file, it isempty if there are none"""
    tournament = Tournament(name)
    try:
        for row in read_rows(TEAMS_FILE):
            team = tournament.add_team(row[0])
            team.wins = int(row[1])
            team.losses = int(row[2])
        for row in read_rows(PLAYERS_FILE):
            team = tournament.find_team(row[0])
            team.add_player(Player(row[1], row[2], int(row[3])))
        for row in read_rows(MATCHES_FILE):
            played = row[4] == "yes"
            match = Match(row[0], row[1], int(row[2]), int(row[3]), played)
            tournament.matches.append(match)
    except FileNotFoundError:
        print("No saved data found. Starting a new tournament.")
    return tournament