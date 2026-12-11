import csv
import time

class InvalidResultError(Exception):
    """
    Raised as methods must accept win, loss, or tie regardless of capitalization.
    Any other value, including non-string values, will raise this.
    """
    pass

class Player:

    series_wins = 0
    series_losses = 0
    series_ties = 0
    round_wins = 0
    round_losses = 0
    round_ties = 0

    def __init__(self,name:str,plays:list):
        self.name = name
        self.plays = plays
        self.series = [self.series_wins, self.series_ties, self.series_losses]
        self.rounds = [self.round_wins, self.round_ties, self.round_losses]
    
    def get_play(self,round,number):
        pass

    def record_round(self,result):
        pass
    
    def record_series(self,result):
        pass

    def __str__(self):
        """Return a readable account of the tournament."""
        # return f"Name: {self.name} | Series: Wins {self.series[0]} Ties {self.series[1]} Losses {self.series[2]} | Rounds: Wins {self.rounds[0]} Ties {self.rounds[1]} Losses {self.rounds[2]}"
        returnstr = ""
        for key, val in vars(self).items():
            returnstr += f"{key.ljust(6).upper()} | {val}\n"
        return returnstr



if __name__ == "__main__":
    players = [Player("test1", ["r","p","s","s","p"]),Player("test2", ["p","r","r","s","p"])]
    for idx, player in enumerate(players):
        print(f"Player #{idx+1}")
        print(player)