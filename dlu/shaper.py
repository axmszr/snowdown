# Symmetries
# 8 - 0 refl & 4/4 rot (e.g. CANE)
# 4 - 0 refl & 2/4 rot (e.g. SCARF)
# 2 - 0 refl & 1/4 rot (e.g. ?pinwheel?)
# 4 - 1 refl & 4/4 rot (e.g. TREE)
## ? - 1 refl & 2/4 rot
## ? - 1 refl & 1/4 rot
## ? - 2 refl & 4/4 rot
# 2 - 2 refl & 2/4 rot (e.g. GIFT)
# 1 - 2 refl & 1/4 rot (e.g. STAR)

# MH does not seem to do rotations/reflections that do not change shape
# --> no skins
# MH reflects the non-reflexive shapes

def make_shape(name, refl, rot, *tiles):
    rots = [tiles]
    for i in range(1, rot):
        tiles = tuple((-tile[1], tile[0]) for tile in tiles)
        rots.append(tiles)

    refls = []
    if refl:
        for shape in rots:
            refls.append(tuple((-tile[0], tile[1]) for tile in shape))

    #return (tuple(rots + refls), 4 // rot)
    return (name, rots + refls)


# uses '@' if the origin is occupied, or 'O' if not
def stringify_form(form):
    # aware that we are reflecting along x=y here
    x_offset = -min(tile[0] for tile in form)
    rows = max(tile[0] for tile in form) + x_offset + 1
    y_offset = -min(tile[1] for tile in form)
    cols = max(tile[1] for tile in form) + y_offset + 1
    grid = [[' '] * cols for _ in range(rows)]
    for x, y in form:
        grid[x + x_offset][y + y_offset] = '#'
    grid[x_offset][y_offset] = '@O'[grid[x_offset][y_offset] == ' ']

    grid = ["    " + ''.join(row) for row in grid]
    return '\n'.join(grid)


def print_all_forms(shape):
    lines = [f"  {i+1}.\n{stringify_form(shape[1][i])}"
             for i in range(len(shape[1]))]
    print('\n\n'.join(lines))

# Note there is some vertical mirroring in the sketches below for convenience
########
#NAME   = make_shape(full name,
#                    chirality, num of rotated forms,
#                    *extremes,
#                    *rest)                             #sketch from (0,0)

CANE    = make_shape("Candy Cane",
                     True, 4,
                     (0,1), (3,0),                      ####
                     (1,1), (2,1), (3,1), (2,0))          ##

CANDLE  = make_shape("Chamberstick Candle",
                     False, 4,                           #
                     (0,0), (1,2), (2,0),                #
                     (1,0), (1,1))                      ###

COOKIE  = make_shape("Crescent Cookie",
                     False, 4,                          ##
                     (0,0), (1,2),                      #
                     (1,0), (0,1), (0,2))               ##

GIFT4   = make_shape("Small Gift",
                     False, 1,
                     (0,0), (1,1),                      ##
                     (0,1), (1,0))                      ##

GIFT6   = make_shape("Large Gift",
                     False, 2,                          ##
                     (0,0), (1,2),                      ##
                     (0,2), (1,0), (0,1), (1,1))        ##

HAT     = make_shape("Magical Hat",
                     False, 4,                           ##
                     (0,0), (2,2), (3,0),                ##
                     (1,2), (2,0), (1,0), (1,1), (2,1)) ####

LOG     = make_shape("Yule Log",
                     False, 2,
                     (0,0), (4,0),
                     (1,0), (2,0), (3,0))               #####

SCARF   = make_shape("Cozy Scarf",
                     True, 2,
                     (0,0), (2,1),                       ##
                     (1,0), (1,1))                      ##

STAR    = make_shape("Winter Star",
                     False, 1,                           #
                     (0,1), (2,1),                      ###
                     (1,2), (1,0), (1,1))                #

TREE    = make_shape("Holiday Tree",
                     False, 4,                           #
                     (0,0), (1,2), (2,0),               ###
                     (0,1), (2,1), (1,0), (1,1))        ###

WREATH  = make_shape("Festive Wreath",
                     False, 1,                          ###
                     (0,0), (2,2), (0,2), (2,0),        # #
                     (0,1), (1,2), (2,1), (1,0))        ###
