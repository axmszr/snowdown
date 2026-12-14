from dlu.snowdown import *
import time

BORDER = "  " + '=' * (COLS * 2 - 1)
NEW_MOVE_PARA = "\nPlease input your new move in the form:" +\
                "\n    'X Y Z'\nwhere" +\
                "\n  X is the row from the top (0-indexing)" +\
                "\n  Y is the column from the left (0-indexing)" +\
                "\n  Z is 0 for a miss, 1 for a hit" +\
                ", or 2 for a completed shape" +\
                "\nOr, if using the suggested move, simply provide Z."
OVERLAP_PARA = "If this was a mistake with the latest input" +\
               " (as expected from the buffoon you are)" +\
               ", you may try again." +\
               " Otherwise, you may have to restart lol l00ser."

########

def next_move(state, fast):
    print("Getting counts...")
    start = time.time()
    if state.hits or state.misses:
        counts = state.get_counts()
    else:
        counts = state.get_first_counts()
    
    if fast:
        move = state.best_move(counts)
    else:
        move = state.most_move(counts)
    dur = round(time.time() - start, 3)

    if move == NO_BOARDS:
        print("You (not I) dun goofed somewhere. There are 0 possible boards.")
        return ()
    if move == ONE_BOARD:
        print("Only one possible board:")
        print_board(state.boards[0])
        return ()

    best_count = counts[move[0]][move[1]]
    p = round(best_count/len(state.boards), 5)
    print(f"Found in {dur}s, with\n  P_hit = {p}")
    if fast:
        delta = abs(best_count - len(state.boards) / 2)
        print(f"  delta = {delta}")
    else:
        print(f"  count = {best_count}")
    print(f"Best move: {move}")
    
    return move


def ask_move(state, suggested):
    x, y = suggested
    z = 3
    print_hitmiss(state.hits, state.misses, x, y, z)
    print(NEW_MOVE_PARA)

    while True:
        abc = input("\nNew move:\n")
        while not check_move(abc):
            abc = input("\nTry again bodoh:\n")

        if len(abc) == 1:
            x, y = suggested # to avoid x, y replacement in other case
            z = int(abc)
        else:
            x, y, z = [int(a) for a in abc.split(' ')]
            if state.already_hitmiss((x, y)):
                print(f"\n{(x, y)} has already been checked:")
                print_hitmiss(state.hits, state.misses)
                print(OVERLAP_PARA)
                continue
        
        print(f"\n--> {'HIT' if z else 'MISS'} at {(x, y)}")
        print_hitmiss(state.hits, state.misses, x, y, z)
        correct = input("Is this correct? 1 for YES, 0 for NO.\n")
        while not check_check(correct):
            correct = input("Come, practice your literacy again:\n")

        if int(correct):
            return (x, y, z)
        else:
            print("\nStupiak lah you.")

    raise Exception("How did we get here?")


def do_move(state, move):
    x, y, z = move
    print("\nUpdating possible boards...")
    (state.add_miss, state.add_hit, state.add_hit)[z]((x, y))
    print_state(state, False)

########

def check_move(abc):
    # catch quick answers
    if len(abc) == 1 and abc in '012':
        return True

    try:
        xyz = [int(a) for a in abc.split(' ')]
    except ValueError:
        print("That's not in the right format >:(")
        return False

    try:
        x, y, z = xyz
    except ValueError:
        print(f"{len(xyz)} arguments found instead of three >:(")
        return False

    if x < 0 or x >= ROWS:
        print(f"X = {x} is out of range >:(")
        return False
    if y < 0 or y >= COLS:
        print(f"Y = {y} is out of range >:(")
        return False
    if z < 0 or z > 2:
        print(f"Z = {z} is not an accepted input >:(")
        return False

    return True


def check_check(a):
    try:
        x = int(a)
    except ValueError:
        print("That's literally not a number wth.")
        return False

    if x not in (0, 1):
        print("Follow instructions can or not.")
        return False

    return True

########

def print_board(board):
    print(BORDER)
    for row in board:
        row_str = ['X' if b == '1' else '.' for b in \
                   bin(row)[-1:1:-1].ljust(COLS, '0')]
        print("  " + ' '.join(row_str))
    print(BORDER)


def print_hitmiss(hits, misses, *highlight):
    states = [["." for col in range(COLS)]
             for row in range(ROWS)]
    for hit in hits:
        states[hit[0]][hit[1]] = '1'
    for miss in misses:
        states[miss[0]][miss[1]] = '0'
    if highlight:
        x, y, z = highlight
        states[x][y] = 'oi!?'[z]

    print(BORDER)
    for state in states:
        print("  " + ' '.join(state))
    print(BORDER)


def print_state(state, with_board):
    num_boards = len(state.boards)
    if with_board:
        print_hitmiss(state.hits, state.misses)
    print(f"  Possible boards: {num_boards}")
    print(f"  ~{round(math.log(num_boards, 2))} more steps for full info.\n")

########

def play(shapes, hits, misses, fast):
    if fast:
        print("In FAST mode - halving pool with each move.\n")
    else:
        print("In SLOW mode - greeding for hits.\n")
    print(f"{sum(len(shape) for shape in shapes)} forms" +\
          f" over {len(shapes)} shapes. Generating boards...")
    start = time.time()
    state = Boards(shapes, hits, misses)
    dur = round(time.time() - start, 3)
    print(f"Took {dur}s.")
    print_state(state, True)

    try:
        print("Press CTRL+C anytime to end the session" +\
              " and print the latest hits & misses.\n")
        while suggested := next_move(state, fast):
            move = ask_move(state, suggested)
            do_move(state, move)
    except KeyboardInterrupt:
        print("\nUser requested to end session.")

    # Just to print tuples without spaces
    hit_str = ", ".join(f"({hit[0]},{hit[1]})" for hit in state.hits)
    miss_str = ", ".join(f"({miss[0]},{miss[1]})" for miss in state.misses)
    print(f"To save for future use:\nhits    = [{hit_str}]\n" +\
          f"misses  = [{miss_str}]\nIt's over! Hooray!")
    return state
