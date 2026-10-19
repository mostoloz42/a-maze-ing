#! /usr/bin/env python3

import random
import sys


class MazeGenerator:
    """Generates and renders a maze using a randomised iterative backtracker.

    The maze is stored as a 2D grid of integers where each value encodes which
    walls are closed using a 4-bit bitmask (N=bit0, E=bit1, S=bit2, W=bit3).
    """

    def __init__(self, width: int, height: int, seed: str | None =
                 None) -> None:
        """Set up an empty maze grid ready to be carved.

        All cells start with all four walls closed (value 15 = 0b1111).
        No paths are carved yet; call generate() to do that.

        self.movs records dy, dx, opposite, cell mask to substract to current
        cell and mask to substract to next cell.

        Args:
            width: Number of columns in the maze.
            height: Number of rows in the maze.
            seed: Seed for reproducible generation or generate one randomly.
        """

        self.width = width + 2
        self.height = height + 2
        self.seed = seed.strip() if seed else None
        self._matrix = [[0b1111 for _ in range(self.width)]
                        for _ in range(self.height)]
        self.visited = [[False for _ in range(self.width)]
                        for _ in range(self.height)]
        for pos_x in range(self.width):
            self.visited[0][pos_x] = True
            self.visited[self.height - 1][pos_x] = True
        for pos_y in range(self.height):
            self.visited[pos_y][0] = True
            self.visited[pos_y][self.width - 1] = True
        self.movs: dict[str, tuple[int, int, str, int, int]] = {
            'N': (-1, 0, 'S', 0b0001, 0b0100),
            'E': (0, 1, 'W', 0b0010, 0b1000),
            'S': (1, 0, 'N', 0b0100, 0b0001),
            'W': (0, -1, 'E', 0b1000, 0b0010)
        }

    @property
    def matrix(self) -> list[list[int]]:
        """Generates the matrix without sentinel borders.

        Made as a property it allows to call self.matrix as
        if it were a variable transparently. Real matrix is now
        self._matrix

        Returns:
            The maze matrix without sentinel borders.
        """
        return [row[1:-1] for row in self._matrix[1:-1]]

    def gen_42(self, entry_yx: tuple[int, int], exit_yx: tuple[int, int]
               ) -> str:
        """Generate a 42 pattern inside the maze if possible.

        Its size is 7x5 so first we should check if the maze size is at least
        9x7, but we use a sentinel border so size go to 11x7 and there are a
        border cells that we should bear in mind.

        Also we check here if entry and exit points are painted in the place
        of the 42 pattern.

        Args:
            entry_yx: entry point of the maze
            exit_yx: exit point of the maze

        Returns:
            A text saying if the 42 pattern have been generated or not.

        Exit with error:
            If entry or exit points are inside 42 pattern

        """

# Instead 9 and 7 (pattern's size plus 2), we use 11 and 9 because of 2 extra
# cells for Sentinel Border.
        if self.width < 11 or self.height < 9:
            return ("Error: 42 pattern will be omitted since the maze is "
                    "not big enough for it")
        else:
            print()
        pattern = [
            [1, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 0, 1, 1, 1],
            [0, 0, 1, 0, 1, 0, 0],
            [0, 0, 1, 0, 1, 1, 1]
        ]

# Instead -7 and -5 (pattern's size), we use -9 and -7 because of 2 extra cells
# for Sentinel Border. And we add 1 to position for the extra border cell.
        start_y = (self.height - 7) // 2 + 1
        start_x = (self.width - 9) // 2 + 1
        # Adapt entry_yx and exit_yx to sentinel borders mapping
        sentinel_entry_yx = (entry_yx[0] + 1, entry_yx[1] + 1)
        sentinel_exit_yx = (exit_yx[0] + 1, exit_yx[1] + 1)
        for pattern_y in range(5):
            for pattern_x in range(7):
                if pattern[pattern_y][pattern_x] == 1:
                    pos_y = start_y + pattern_y
                    pos_x = start_x + pattern_x
                    if (pos_y, pos_x) == sentinel_entry_yx:
                        print("Error: ENTRY coordinates cannot be inside the "
                              "central 42 pattern.", file=sys.stderr)
                        sys.exit(1)
                    if (pos_y, pos_x) == sentinel_exit_yx:
                        print("Error: EXIT coordinates cannot be inside the "
                              "central 42 pattern.", file=sys.stderr)
                        sys.exit(1)
                    self.visited[pos_y][pos_x] = True
        return ("42 pattern added correctly")

    def generate(self) -> None:
        """Aply the DFS algorithm to carve the maze destroying walls.

        It follows the random movement of the algorithm, at start cell in
        movement direction, and at end cell in opposite one. It saves the
        path of movements and go back when no more movements are available
        in a cell, until it founds more movements or finally the path is
        empty so all cells have been visited.
        """
        posx: int = 1
        posy: int = 1
        mov: str
        path: list[str] = []
        available: list[str] = []

        random.seed(self.seed)
        self.visited[posy][posx] = True
        while True:
            available = [
                nswe for nswe, (dy, dx, _, _, _) in self.movs.items()
                if not self.visited[posy + dy][posx + dx]
            ]
            if not available:
                if not path:
                    return
                mov = self.movs[path.pop()][2]
                dy, dx, _, _, _ = self.movs[mov]
                posy += dy
                posx += dx
            else:
                mov = random.choice(available)
                path.append(mov)
                dy, dx, _, mask_current, mask_next = self.movs[mov]
                self._matrix[posy][posx] &= ~mask_current
                posy += dy
                posx += dx
                self._matrix[posy][posx] &= ~mask_next
                self.visited[posy][posx] = True

    def no_dead_ends(self) -> None:
        """Search and remove any dead-ends so it will make the maze imperfect.

        With no dead-ends will comply with all subject requirements about
        corners, center, and (ideally) not dead-ends.

        Start from (1,1) cell, check if it is a dead end. If so, it removes a
        wall that is not shared with border or 42 pattern (the ones with the 4
        walls). And it is checked wich in wich directions wall exist so are
        available for removing.
        """
        posx: int
        posy: int
        mov: str
        available: list[str] = []

        random.seed(self.seed)
        for posy in range(1, self.height - 1):
            for posx in range(1, self.width - 1):
                if self._matrix[posy][posx].bit_count() == 3:
                    available = [
                        nswe for nswe, (dy, dx, _, mask_current, _)
                        in self.movs.items()
                        if self._matrix[posy + dy][posx + dx].bit_count() != 4
                        and (self._matrix[posy][posx] & mask_current) != 0]
                    if available:
                        mov = random.choice(available)
                        dy, dx, _, mask_current, mask_next = self.movs[mov]
                        self._matrix[posy][posx] &= ~mask_current
                        self._matrix[posy + dy][posx + dx] &= ~mask_next
