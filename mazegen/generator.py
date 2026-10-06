import random


class MazeGenerator:
    """Generates and renders a maze using a randomised iterative backtracker.

    The maze is stored as a 2D grid of integers where each value encodes which
    walls are closed using a 4-bit bitmask (N=bit0, E=bit1, S=bit2, W=bit3).
    """

    def __init__(self, width: int, height: int, seed: int | None =
                 None) -> None:
        """Set up an empty maze grid ready to be carved.

        All cells start with all four walls closed (value 15 = 0b1111).
        No paths are carved yet; call generate() to do that.

        self.movs records dx, dy, opposite, cell mask to substract to current
        cell and mask to substract to next cell.

        Args:
            width: Number of columns in the maze.
            height: Number of rows in the maze.
            seed: Seed for reproducible generation or generate one randomly.
        """

        self.width = width + 2
        self.height = height + 2
        self.seed = seed
        if seed is not None:
            random.seed(seed)
        self.matrix = [[0b1111 for _ in range(self.height)]
                       for _ in range(self.width)]
        self.visited = [[False for _ in range(self.height)]
                        for _ in range(self.width)]
        for pos_x in range(self.width):
            self.visited[pos_x][0] = True
            self.visited[pos_x][self.height - 1] = True
        for pos_y in range(self.height):
            self.visited[0][pos_y] = True
            self.visited[self.width - 1][pos_y] = True
        self.movs: dict[str, tuple[int, int, str, int, int]] = {
            'N': (0, -1, 'S', 0b1000, 0b0010),
            'E': (1,  0, 'W', 0b0100, 0b0001),
            'S': (0,  1, 'N', 0b0010, 0b1000),
            'W': (-1, 0, 'E', 0b0001, 0b0100)
        }

    def paint_42(self) -> str:
        """Paint a 42 pattern inside the maze if possible. Its size is 7x5 so
        first we should check if the maze size is at least 9x7, but we use a
        sentinel border so size go to 11x7 and there are a border cells that
        we should bear in mind"""

# Instead 9 and 7 (pattern's size plus 2), we use 11 and 9 because of 2 extra
# cells for Sentinel Border.
        if self.width < 11 or self.height < 9:
            return ("Error: 42 pattern will be omitted since the maze is "
                    "not big enough for it")
        pattern = [
            [1, 0, 1, 0, 1, 1, 1],
            [1, 0, 1, 0, 0, 0, 1],
            [1, 1, 1, 0, 1, 1, 1],
            [0, 0, 1, 0, 1, 0, 0],
            [0, 0, 1, 0, 1, 1, 1]
        ]

# Instead -7 and -5 (pattern's size), we use -9 and -7 because of 2 extra cells
# for Sentinel Border. And we add 1 to position for the extra border cell.
        start_x = (self.width - 9) // 2 + 1
        start_y = (self.height - 7) // 2 + 1
        for pattern_y in range(5):
            for pattern_x in range(7):
                # The pattern first coordinate is columns, so it's y, not x.
                if pattern[pattern_y][pattern_x] == 1:
                    pos_x = start_x + pattern_x
                    pos_y = start_y + pattern_y
                    self.visited[pos_x][pos_y] = True
        return ("42 pattern added correctly")

    def generate(self) -> None:
        """Carve paths through the maze using a randomised iterative
        backtracker algorithm: DFS (Depth-First Search).

        Starts from the (1,1) cell and repeatedly moves to a random unvisited
        neighbour, removing the wall between them. When no unvisited neighbours
        are available, it backtracks to the previous cell. This continues until
        every cell has been visited, producing a perfect maze.
        """

        posx: int = 1
        posy: int = 1
        mov: str
        path: list[str] = []
        available: list[str] = []

        self.visited[posx][posy] = True
        while True:
            available = [
                direction for direction, (dx, dy, _, _, _) in self.movs.items()
                if not self.visited[posx + dx][posy + dy]
            ]
            if not available:
                if not path:
                    return
                mov = self.movs[path.pop()][2]
                dx, dy, _, _, _ = self.movs[mov]
                posx += dx
                posy += dy
            else:
                mov = random.choice(available)
                path.append(mov)
                dx, dy, _, mask_current, mask_next = self.movs[mov]
                self.matrix[posx][posy] -= mask_current
                posx += dx
                posy += dy
                self.matrix[posx][posy] -= mask_next
                self.visited[posx][posy] = True
