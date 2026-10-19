from typing import cast


def extract_paths(bin_value: int) -> list[str]:
    """ Extracts the paths not blocked by walls.

        It bases on the binary value in the coordinates in the maze matrix
        to determine the paths available.

        Args:
            bin_value: the binary value of the maze matrix in the coordinates
            where the solver is

        Returns:
            A list of strings representing which cardinal directions are not
            blocked by walls
    """
    paths: list[str] = list()
    div: int = 1000
    while (div > 0):
        if (bin_value // div == 0):
            match div:
                case 1000:
                    paths.append("W")
                case 100:
                    paths.append("S")
                case 10:
                    paths.append("E")
                case 1:
                    paths.append("N")
        bin_value %= div
        div //= 10
    return paths


def move(coord: tuple[int, int], dir: str) -> tuple[int, int]:
    """ Modifies the coordinates it receives based on the direction we want
        to go to.

        Args:
            coord: the current coordinates
            dir: where we want to move (W|S|E|N)

        Returns:
            The new coordinates where the solver needs to be
    """
    match dir:
        case "N":
            return ((coord[0] - 1, coord[1]))
        case "W":
            return ((coord[0], coord[1] - 1))
        case "S":
            return ((coord[0] + 1, coord[1]))
        case "E":
            return ((coord[0], coord[1] + 1))
        case _:
            print("Unknown direction")
            return (coord)


def maze_solver(matrix: list[list[int]], entry_yx: tuple[int, int],
                exit_yx: tuple[int, int]) -> tuple[bool, str]:
    """ Solves the maze from entry_yx to exit_yx.

        It uses BFS agorithm to solve the maze and return a tuple containing
        whether it managed to find a solution and the directions you need
        to take from  the entry point to get to the exit.

        Args:
            matrix: the maze to solve, received as a list of integers ranging
                    from 0 to 15
            entry_yx: entry point of the maze
            exit_yx: exit point of the maze

        Returns:
            A tuple containing if the maze can be solved and the solution path
            as a string of directions represented as cardinal points
    """
    visited: list[tuple[int, int]] = cast(list[tuple[int, int]],
                                          list((entry_yx)))
    queue: list[tuple[str, tuple[int, int]]] = list()

    if (matrix[entry_yx[0]][entry_yx[1]] == 15):
        print("Couldn't find path to exit")
        return (False, "")
    elif (matrix[exit_yx[0]][exit_yx[1]] == 15):
        print("Couldn't find path to exit")
        return (False, "")
    queue.append(("", entry_yx))
    while (len(queue) > 0):
        visited.append(queue[0][1])
        if (queue[0][1] == exit_yx):
            return (True, queue[0][0])
        bin_value: int = int(f"{matrix[queue[0][1][0]][queue[0][1][1]]:b}")
        avl_dirs: list[str] = extract_paths(bin_value)
        for dir in avl_dirs:
            if (move(queue[0][1], dir) not in visited):
                queue.append((queue[0][0] + dir, move(queue[0][1], dir)))
        queue.pop(0)
    return ((False, ""))
