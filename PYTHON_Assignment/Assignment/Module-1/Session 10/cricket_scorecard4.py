team_players = (
    "Gill",
    "Rohit",
    "Rinku",
    "Rahul",
    "Surya",
    "Hardik",
    "Jadeja",
    "Pant",
    "Bumrah",
    "Shami",
    "Siraj"
)

team_runs = (
    85, 45, 67, 32, 92,
    28, 55, 18, 10, 5, 12
)

reserves = (
    "Dhoni",
    "Ishan",
    "Deepak"
)

print("Openers:", team_players[0:2])
print("Middle Order:", team_players[2:7])
print("Last Three Players:", team_players[-3:])
print("Captain:", team_players[0])
print("Last Player:", team_players[-1])

print("\nPlayer Scores:")
for i in range(len(team_players)):
    print(team_players[i], "-", team_runs[i])

highest = team_runs[0]

for runs in team_runs:
    if runs > highest:
        highest = runs

top_index = team_runs.index(highest)
print("\nHighest Runs:", highest)
print("Top Scorer:", team_players[top_index])

full_squad = team_players + reserves

print("\nTotal Squad Size:", len(full_squad))
for name in full_squad:
    print(name)

players_list = list(team_players)
players_list[6] = reserves[0]
team_players = tuple(players_list)

print("\nFinal Scorecard:")

total_runs = 0

for i in range(len(team_players)):
    print(team_players[i], "-", team_runs[i])
    total_runs += team_runs[i]

print("Total Runs:", total_runs)