"""Main program: A menu for the esports tournament manager"""

import sys

from player import Player
from storage import load_data, save_data


def show_menu():
    """Prints the menu"""
    print("\n1. Add team")
    print("2. Add player to team")
    print("3. Create matches")
    print("4. Record match result")
    print("5. Show standings")
    print("6. Show matches")
    print("7. Show team players")
    print("8. Add kills to player")
    print("9. Change player role")
    print("0. Save and exit")


def get_number(prompt):
    """Asks for a whole number until the user types one"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please type a whole number.")


def get_team(tournament):
    """Ask for a team name and return the team"""
    name = input("Team name: ").strip()
    team = tournament.find_team(name)
    if team is None:
        raise ValueError("That team does not exist.")
    return team


def get_player(tournament):
    """Ask for a team and a player nickname and return the player"""
    team = get_team(tournament)
    player = team.find_player(input("Player nickname: ").strip())
    if player is None:
        raise ValueError("That player is not in this team.")
    return player


def main():
    """Loads the data and runs the menu until the user exits it themselves"""
    try:
        tournament = load_data("Call Of Duty Championship League 2026")
    except (ValueError, IndexError):
        print("The data files are damaged. Fix or delete the data folder.")
        sys.exit(1)

    print(f"Welcome to the {tournament.name}!")
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                team = tournament.add_team(input("Team name: ").strip())
                print(f"Added team {team.name}.")
            elif choice == "2":
                team = get_team(tournament)
                nickname = input("Nickname: ").strip()
                role = input("Role: ").strip()
                team.add_player(Player(nickname, role))
                print(f"{nickname} joined {team.name}.")
            elif choice == "3":
                created = tournament.create_matches()
                print(f"{created} new match(es) created.")
            elif choice == "4":
                number = get_number("Match number: ")
                score1 = get_number("Score of first team: ")
                score2 = get_number("Score of second team: ")
                tournament.record_result(number, score1, score2)
                print("Result saved.")
            elif choice == "5":
                if len(tournament.teams) == 0:
                    print("No teams yet.")
                else:
                    print(tournament.get_standings().to_string(index=False))
            elif choice == "6":
                for number, match in enumerate(tournament.matches, start=1):
                    print(f"{number}. {match.get_info()}")
                if len(tournament.matches) == 0:
                    print("No matches yet.")
            elif choice == "7":
                team = get_team(tournament)
                for player in team.players:
                    print("-", player.get_info())
                if len(team.players) == 0:
                    print("This team has no players yet.")
            elif choice == "8":
                player = get_player(tournament)
                player.add_kills(get_number("Kills to add: "))
                print(player.get_info())
            elif choice == "9":
                player = get_player(tournament)
                player.change_role(input("New role: ").strip())
                print(player.get_info())
            elif choice == "0":
                save_data(tournament)
                print("Data saved. Goodbye!")
                sys.exit()
            else:
                print("Invalid option, try again.")
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
