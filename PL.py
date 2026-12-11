import csv
import time

class InvalidResultError(Exception):
    """
    Raised as methods must accept win, loss, or tie regardless of capitalization.
    Any other value, including non-string values, will raise this.
    """
    pass

class Player:

    SERIES_WINS = 0
    SERIES_TIES = 0
    SERIES_LOSSES = 0
    ROUND_WINS = 0
    ROUND_TIES = 0
    ROUND_LOSSES = 0

    def __init__(self,name:str,plays:list):
        """
        Initialize the name, plays and statistics.
        """
        self.name = name
        self.plays = plays
        self.series = [self.SERIES_WINS, self.SERIES_TIES, self.SERIES_LOSSES]
        self.rounds = [self.ROUND_WINS, self.ROUND_TIES, self.ROUND_LOSSES]
    
    def get_play(self,round,number):
        """
        Return the play for match 1 through 5 (one-based).
        """
        pass

    def record_round(self,result):
        """
        Increment the appropriate round statistic.
        """
        pass
    
    def record_series(self,result):
        """
        Increment the appropriate series statistic.
        """
        pass

    def __str__(self):
        """
        Return a readable representation of the player and statistics.
        """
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
    