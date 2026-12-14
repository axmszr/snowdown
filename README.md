### Getting Started
- You should only need to run and edit main.py.

- Change the `shapes` variable as needed, referring to the list at the top.

- Coordinates are `(ROW, COL)`. `(0, 0)` is the top-left corner. From there, count `ROW` steps down, then `COL` steps to the right, tracing an 'L'.

- `combos.txt` holds a few shape combinations, including their number of configurations and best starting position. If you encounter a combination not in it yet (and are starting from an empty grid), please do drop a PR to update the list.

- I have not done nearly enough stress testing, particularly with user input error handling. Please let me know if anything goes wrong or looks strange.

### Performance Stuff
- Existing hits, misses, and fixed shapes speed up the initial generation. In the current algo, their impact on set-up time increases from left to right.

- If starting from scratch, expect anywhere from 10 seconds to 3 mins of waiting for the initial generation. Algo enjoyers, please take a look to see if it can be made more efficient!

### Fixing Shapes
- Completed shapes can be "fixed" on the board so the code knows to ignore that shape moving forward and that the relevant tiles do not belong to another shape.

- Fixed shapes are given in the same index order as the shapes list, in the form `(FORM, ROW, COL)`, or `None` if it has not yet been fixed. `FORM` denotes the shape's orientation, while `ROW` and `COL` refer to the coordinates of the origin of that shape.

- It is recommended to let the programme suggest these values (i.e. declare a completed shape during runtime) as the ordering and origin placement are not transparent without the UI.

- The UX for fixing a shape is a bit clunky at the moment. For example, each fixing must be accompanied by a Hit somewhere on the grid. This fixing is independent of said Hit and the current state of the board (barring impossible placements). While convenient, it is probably unintuitive.



