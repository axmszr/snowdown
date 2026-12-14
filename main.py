from dlu.uiux import *

# Shapes:
#   CANE, CANDLE, COOKIE, GIFT4, GIFT6,
#   HAT, LOG, SCARF, STAR, TREE, WREATH

# First coordinate is row, from top to bottom
# Second coordinate is column, from left to right
# Start from (0,0) in the top-left, then trace an 'L' shape

# e.g.
# Solved:
#  =====================
#  X . . . . X X X . . .
#  X X X . . X . X . . .
#  X . X X . X X X . . .
#  . . X X X . X X . . .
#  . . X X . . X X . . .
#  . . . . . . X X . . .
#  =====================
#
# Current info:
#  =====================
#  . . . . . . 1 1 . . .
#  . 1 1 0 . 1 0 . 0 . .
#  . 0 . . 0 . . . . . .
#  . . . . . . 2 2 0 . .
#  . . . . . 0 2 2 . . .
#  . . . . . . 2 2 . . .
#  =====================

########    

shapes  = [GIFT4, HAT, LOG, STAR]

hits    = [(2,2), (3,2), (2,1), (1,2), (2,3), (2,8), (3,8), (3,9), (2,9), (4,8), (4,9), (1,8), (0,7), (0,8), (1,7), (2,6), (2,7)]
misses  = [(3,1), (3,7), (1,9)]
fixed   = [(0, 3, 8), None, None, (0, 1, 1)]
# next (4,4)

#hits, misses, fixed = [], [], [] # for easy testing

########

state   = play(shapes, hits, misses, fixed, False)

# True  - FAST mode, max's entropy/min's steps til full info
# False - SLOW mode, max's hits/min's misses til full info (generally better)
