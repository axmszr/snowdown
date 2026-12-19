from dlu.snowdown import *
import time

NEW_MOVE_PARA = "\nPlease input your new move in the form:" +\
                "\n    'X Y Z'\nwhere" +\
                "\n  X is the row from the top (0-indexing)" +\
                "\n  Y is the column from the left (0-indexing)" +\
                "\n  Z is 0 for a miss, 1 for a hit" +\
                ", or 2 for a hit + to fix a shape" +\
                "\nOr, if using the suggested move, simply provide Z" +\
                " (no confirmation)."
OVERLAP_PARA = "\nIf this was a mistake with the latest input" +\
               " (as expected from the buffoon you are)" +\
               ", you may try again." +\
               " Otherwise, you may have to restart lol l00ser."
INTERACTION_PARA = "\nPress CTRL+C anytime to end the session" +\
                   " and print the latest hits & misses." +\
                   "\nUser may opt to skip Z = 2 flags (see later)" +\
                   " as Z = 1 is sufficient."

########

def next_move(state, fast):
    print("\nGetting counts...")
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
        print("\nYou (not I) dun goofed somewhere. There are 0 possible boards.")
        return ()
    if move == ONE_BOARD:
        print("\nOnly one possible board:")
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
    state.print_hitmissfix(move + (-1,))
    print(f"Best move: {move}")
    
    return move


def ask_move(state, suggested):
    print(NEW_MOVE_PARA)

    while True:
        abc = input("\nNew move:\n")
        while not check_move(abc):
            abc = input("Try again bodoh:\n")

        if len(abc) == 1:
            return (suggested, int(abc))

        xyz = [int(a) for a in abc.split(' ')]
        tile = xyz[:2]
        hit = xyz[2]
        if state.already_hitmiss(tile):
            print(f"\n{tile} has already been checked:")
            state.print_hitmissfix()
            print(OVERLAP_PARA)
            continue

        print(f"\n--> {'HIT' if hit else 'MISS'} at {tile}")
        state.print_hitmissfix(xyz)
        correct = input("Is this correct? 1 for YES, 0 for NO.\n")
        while not check_index(correct, 2):
            correct = input("Come, practice your literacy again:\n")
        if int(correct):
            return (tile, hit)
        print("\nStupiak lah you.")

    raise RuntimeError("How did we get here?")


def do_move(state, tile, hit):
    print("\nUpdating possible boards...")
    if hit:
        state.add_hit(tile)
    else:
        state.add_miss(tile)
    state.print_state(False)


def ask_shape(state):
    idcs = tuple(i for i in range(len(state.fixed)) if not state.fixed[i])
    n = len(idcs)
    while True:
        print("\nWhich shape was completed?")
        for j in range(n):
            i = idcs[j]
            print(f"  {j+1}. {state.shapes[i][0]}")
        shape_j = input("Please input the corresponding number:\n")
        while not check_index(shape_j, n+1):
            shape_j = input("Hello, can count or not? Try again:\n")
        shape_i = idcs[int(shape_j)-1]

        shape = state.shapes[shape_i]
        if len(shape[1]) == 1:
            form_i = 0
            print("\nThe orientation is:")
            print(stringify_form(shape[1][0]))
        else:
            print()
            print_all_forms(shape)
            form_i = input("\nWhich orientation is it in?\n")
            while not check_index(form_i, len(shape[1])+1):
                form_i = input("Illiteracy is a pandemic. Try again:\n")
            form_i = int(form_i) - 1

        print("\nThe origin of the shape is the location of the 'O'/'@'.")
        origin = input("In the form 'X Y', where is the origin?\n")
        while not check_move(origin + ' 1'):
            origin = input("I know it's hard but at least try thx:\n")
        x_o, y_o = [int(c) for c in origin.split(' ')]

        xyzs = []
        for x, y in shape[1][form_i]:
            x += x_o
            y += y_o
            xyzs.append((x, y, 3))
        print()
        state.print_hitmissfix(*xyzs)
        correct = input("Is this correct? 1 for YES, 0 for NO.\n")
        while not check_index(correct, 2):
            correct = input("There are literally only two options:\n")

        if int(correct):
            return (shape_i, form_i, x_o, y_o)
        print("\n... we go again I guess.")
    raise RuntimeError("How did we get here?")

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


def check_index(i, n):
    try:
        x = int(i)
    except ValueError:
        print("That's literally not a number wth.")
        return False

    if x < 0 or x >= n:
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

########

def play(shapes, hits, misses, fixed, fast):
    if not fixed:
        fixed = [None] * len(shapes)
    
    if fast:
        print("In FAST mode - halving pool with each move.\n")
    else:
        print("In SLOW mode - greeding for hits.\n")

    shapes_fixed = sum(bool(fix) for fix in fixed)
    shapes_left = [shapes[i] for i in range(len(shapes)) if not fixed[i]]
    print(f"{shapes_fixed} shapes fixed. Considering" +\
          f" {sum(len(shape) for shape in shapes_left)} forms" +\
          f" over {len(shapes_left)} shapes.\nGenerating boards...")
    start = time.time()
    state = Boards(shapes, hits, misses, fixed)
    dur = round(time.time() - start, 3)
    print(f"Took {dur}s.")
    state.print_state(True)
    print(INTERACTION_PARA)
    
    try:
        while suggested := next_move(state, fast):
            tile, hit = ask_move(state, suggested)
            do_move(state, tile, hit)
            if hit == 2:
                shape_info = ask_shape(state)
                if not state.fix_shape(*shape_info):
                    print("\nSo that didn't work." +\
                          " We move on as though it's a normal hit.\n")
        print("\nIt's over! Hooray!")   
    except KeyboardInterrupt:
        # To print tuples without spaces
        hit_str = ", ".join(f"({hit[0]},{hit[1]})" for hit in state.hits)
        miss_str = ", ".join(f"({miss[0]},{miss[1]})" for miss in state.misses)
        print("\nUser requested to end session.")
        print(f"To save for future use:\n\nhits    = [{hit_str}]")
        print(f"misses  = [{miss_str}]\nfixed   = {state.fixed}\n")

    return state
