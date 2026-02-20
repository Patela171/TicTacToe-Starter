import numpy as np
import time
import random

players = ["X", "O"]


def play(tics, player):

  if player == 'X':
    other_player = 'O'
  else:
    other_player = 'O'
    
  possible_moves = []
  enemy_moves = []
  if len(tics) == 3 and len(tics[0]) == 3:
    for r in range(3):
      for c in range(3):
        if tics[r][c] == "-":
          possible_moves.append([r, c])
        if tics[r][c] == other_player:
          enemy_moves.append([r, c])
          
    print(enemy_moves)
  
    if len(possible_moves) == 0:
      return "no moves"
    if possible_moves[0] == [0, 0]:
      tics[0][0] = player
    else:
      move = random.choice(possible_moves)
      tics[move[0]][move[1]] = player
    return tics
    
  return "invalid input"


# Start server when `python main.py` is run
if __name__ == "__main__":
  from server import run_server

  run_server({"play": play})
