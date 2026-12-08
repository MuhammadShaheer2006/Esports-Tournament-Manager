# Esports-Tournament-Manager
Menu driven Python program which manages teams, players, matches, and standings by using real Call Of Duty League Championships 2026 data
# Installation
1 - You must have [Python 3.8 or newer](https://www.python.org/downloads/)  
2 - Download or Clone the repository  
3 - Install the external library Pandas  
pip install pandas
# Running the program 
Open a terminal in VS Code and paste the 6 files in individual modules along with a data folder that holds the 3 data files (teams.csv, matches.csv, players.csv).  
Execute main.py to run the program with the default data values or add your own on top of them
# Example Usage
An example of the program is given below
```
1. Add team
2. Add player to team
3. Create matches
4. Record match result
5. Show standings
6. Show matches
7. Show team players
8. Add kills to player
9. Change player role
0. Save and exit
Choose an option: 5

               Team  Wins  Losses  Points  
        FaZe Vegas     4       0      12  
       OpTic Texas     3       2       9  
    Riyadh Falcons     3       2       9  
Paris Gentle Mates     2       2       6  
    Miami Heretics     1       2       3  
      G2 Minnesota     1       2       3  
       Toronto KOI     0       2       0  
        LA Thieves     0       2       0  
```
Invalid actions give a clear message instead of crashing:

Choose an option: 4  
Match number: 1  
Score of first team: 3  
Score of second team: 1  
Error: That match was already played.
# Key Features
1 - Register teams and add players with a maximum limit of 5 per team  
2 - Create a round robin schedule, meaning every teams plays every other team (matches not yet played are not displayed until you press 3 to create those matches)  
3 - Records matches results and any draws or negative scores are rejected  
4 - Standings table is sorted by the teams points  
5 - Tracks players kill in game and changes their roles as needed  
6 - Saves and Loads all data using CSV files format  
7 - Error handling available for invalid input, duplicate teams, missing files and damaged data files
# Files
main.py : Menu and user interaction, the main file to execute  
player.py : Player class, nickname, role, kills  
team.py : Team class, roster and win/loss record  
match.py : Match class, two teams and the score  
tournament.py : Tournament class, teams, schedule, results, standings  
storage.py : Saving and loading the CSV files  
data/teams.csv : Team names with wins and losses  
data/players.csv : Players with team, role and kills  
data/matches.csv : Matches with scores and played status
