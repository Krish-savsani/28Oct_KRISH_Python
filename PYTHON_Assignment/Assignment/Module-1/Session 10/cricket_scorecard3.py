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

print("CRICKET TEAM SCORECARD")

print("\n2 Openers:")
print(team_players[0:2])

print("\nMiddle Order (Position 3 to 7):")
print(team_players[2:7])

print("\nLast 3 Players:")
print(team_players[-3:])

print("\nCaptain:")
print(team_players[0])

print("\nLast Player:")
print(team_players[-1])

team_runs = (
    85, 45, 67, 32, 92,
    28, 55, 18, 10, 5, 12
)

print("\nPLAYER SCORES")

for i in range(len(team_players)):
    print(team_players[i] + ": " + str(team_runs[i]))

highest = team_runs[0]

for runs in team_runs:
    if runs > highest:
        highest = runs

top_index = team_runs.index(highest)

print("\nHighest Score:", highest)
print("Top Scorer:", team_players[top_index])

reserves = (
    "Dhoni",
    "Ishan",
    "Deepak"
)

full_squad = team_players + reserves

print("\nFULL SQUAD")

print("Total Squad Size:", len(full_squad))

for name in full_squad:
    print(name)