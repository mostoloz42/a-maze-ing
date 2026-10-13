from typing import cast


def extract_paths(bin_value: int) -> list[str]:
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


def move(coord: list[int], dir: str) -> list[int]:
    match dir:
        case "N":
            return ([coord[0] - 1, coord[1]])
        case "W":
            return ([coord[0], coord[1] - 1])
        case "S":
            return ([coord[0] + 1, coord[1]])
        case "E":
            return ([coord[0], coord[1] + 1])
        case _:
            print("Unknown direction")
            return (coord)


def maze_solver(matrix: list[list[int]], entry_yx: tuple[int, int],
                exit_yx: tuple[int, int],
                visited: list[tuple[int, int]] = list(),
                path: str = "") -> tuple[bool, str,
                                                   list[tuple[int, int]]]:
    solved: tuple[bool, str, list[tuple[int, int]]] = (False, "", visited)

    if (matrix[entry_yx[0]][entry_yx[1]] == 15):
        print("Couldn't find path to exit")
        return (False, path, visited)
    if (entry_yx == exit_yx):
        return (True, path, visited)

    curr_coord_yx: list[int] = cast(list[int], list(entry_yx))
    visited.append(entry_yx)
    while (curr_coord_yx != cast(list[int], list(exit_yx))):
        if (solved[0]):
            break
        bin_value: int = int(f"{matrix[curr_coord_yx[0]][curr_coord_yx[1]]:b}")
        avl_dirs: list[str] = extract_paths(bin_value)
        for j in avl_dirs:
            if (cast(tuple[int, int],
                     tuple(move(curr_coord_yx, j)) in visited)):
                avl_dirs.remove(j)
        print (avl_dirs)
        if len(avl_dirs) > 1:
            for i in avl_dirs:
                print(curr_coord_yx)
                print ("recursion, yendo hacia", i)
                if (cast(tuple[int, int],
                         tuple(move(curr_coord_yx,
                                    i)) in visited)):
                    avl_dirs.remove(i)
                else:
                    solved = maze_solver(matrix,
                                         cast(tuple[int, int],
                                              tuple(move(curr_coord_yx, i))),
                                         exit_yx, visited)
                    if (not solved[0]):
                        print("removing", i)
                        avl_dirs.remove(i)
                        visited = solved[2]
                    else:
                        path += i + solved[1]
                        return (True, path, visited)
        elif len(avl_dirs) == 0:
            return (False, "", visited)
        curr_coord_yx = move(curr_coord_yx, avl_dirs[0])
        visited.append(cast(tuple[int, int], tuple(curr_coord_yx)))
        path += avl_dirs[0]
    return(True, path, visited)
