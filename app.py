from PL import Player
import csv

file_path = "players.csv"
plays = []
names = []
players = []

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        play = []
        name = row["name"]
        play1 = row["play1"]
        play2 = row["play2"]
        play3 = row["play3"]
        play4 = row["play4"]
        play5 = row["play5"]
        names.append(name)
        play.append(play1)
        play.append(play2)
        play.append(play3)
        play.append(play4)
        play.append(play5)
        plays.append(play)


def get_player(name,plays):
    return Player(name,plays)

idx = 0
for name in names:
    players.append(get_player(name,plays[idx]))
    idx += 1

for idx, player in enumerate(players):
    print(f"Player #{idx+1}")
    print(player)