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
    
    def get_play(self,round_number):
        """
        Return the play for match 1 through 5 (one-based).
        """
        if round_number == 1:
            play = self.plays[0]
        elif round_number == 2:
            play = self.plays[1]
        elif round_number == 3:
            play = self.plays[2]
        elif round_number == 4:
            play = self.plays[3]
        elif round_number == 5:
            play = self.plays[4]

        if play.lower() == "r":
            play = "Rock"
        elif play.lower() == "p":
            play = "Paper"
        elif play.lower() == "s":
            play = "Scissors"
        return play

    def validate(self,result):
        """Normalize win, loss, or tie; reject other values."""
        if not isinstance(result, str) or result.lower() not in ("win", "loss", "tie"):
            raise InvalidResultError("Must pass in 'win', 'loss', or 'tie'.")
        return result.lower()
    
    def record_round(self,result):
        """
        Increment the appropriate round statistic.
        """
        result = self.validate(result)
        key = {"win": "wins", "loss": "losses", "tie": "ties"}[result]
        self.ROUND_WINS += (key == "wins")
        self.ROUND_LOSSES += (key == "losses")
        self.ROUND_TIES += (key == "ties")
    
    def record_series(self,result):
        """
        Increment the appropriate series statistic.
        """
        result = self.validate(result)
        key = {"win": "wins", "loss": "losses", "tie": "ties"}[result]
        self.SERIES_WINS += (key == "wins")
        self.SERIES_LOSSES += (key == "losses")
        self.SERIES_TIES += (key == "ties")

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
    players[0].get_play(1)
    players[0].record_round("win")
    players[0].record_round("loss")
    players[0].record_series("tie")
    players[1].record_series("win")
    players[1].record_round("loss")
    for idx, player in enumerate(players):
        print(f"Player #{idx+1}")
        print(player)
    