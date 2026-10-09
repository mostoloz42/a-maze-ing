#! /usr/bin/env python3

import sys
from typing import cast
from mazeprinter import printmaze
from mazegen.generator import MazeGenerator
from color_helper import Theme
# import random
# from mazegen.solver import MazeSolver


def load_config() -> dict[str, str]:
    """Read the configuration file specified as an argument of program
    Validate the data and return its contents as a tuple.

    Since each line in the file must follow the KEY=VALUE format it could be
    easily parsed. Lines starting with '#' are treated as comments.
    If a key appears more than once, or the format is wrong, the program exits.

    Args:
        No args

    Returns:
        A tuple with all the data needed to paint the maze
    """

    if len(sys.argv) != 2:
        print("Error, you should provide 1 and only 1 parameter, the config")
        print(" Example: a_maze_ing.py config.txt")
        sys.exit(1)
    content: dict[str, str] = {}
    try:
        with open(sys.argv[1], "r") as f:
            for line in f:
                stripped_line = line.strip()
                if stripped_line and not stripped_line.startswith("#"):
                    if "=" in stripped_line:
                        key, value = stripped_line.split("=", 1)
                        key = key.strip().upper()
                        if key in content:
                            print(f"Error: Duplicate parameter '{key}' "
                                  "in configuration file.")
                            sys.exit(1)
                        content[key] = value.strip()
                    else:
                        print(f"Error: Invalid configuration format:"
                              f"'{stripped_line}'")
                        sys.exit(1)
    except FileNotFoundError:
        print(f"Error: configuration file '{sys.argv[1]}' not found.")
        sys.exit(1)
    except PermissionError:
        print("Error: Permission denied reading configuration file ")
        print(f"'{sys.argv[1]}'.")
        sys.exit(1)
    return content


def validate(content: dict[str, str]) -> tuple[int, int, tuple[int, int],
                                               tuple[int, int], str, bool,
                                               str | None]:

    """Check that config values are valid and return them as usable types.

     Reads the raw string dictionary from load_config and converts each value
     to its proper type (int, bool, tuple...). Raises ValueError with a clear
     message if any value is missing, has the wrong type, or is out of range.
     This function doesn't check if entry and exit points are in the 42
     pattern. That will be checked later when we create the matrix of data.

     Args:
         content: Raw config dictionary as returned by load_config.

     Returns:
         A tuple with: width, height, entry_yx (col, rowl), exit_xy (col, row),
         output filename, perfect flag, seed string.

     Raises:
         ValueError: If any config value is invalid or missing.
     """

    try:
        width = int(content["WIDTH"])
    except (KeyError, ValueError):
        raise ValueError("Error: Invalid or missing WIDTH in config file.")
    try:
        height = int(content["HEIGHT"])
    except (KeyError, ValueError):
        raise ValueError("Error: Invalid or missing HEIGHT in config file.")

    if width > 90 or height > 20:
        raise ValueError("Error: Maximum dimensions are WIDTH=90 and "
                         "HEIGHT=20.")
    if width < 5 or height < 5:
        raise ValueError("Error: Minimum dimensions are 5x5.")

    try:
        entry_x, entry_y = map(int, content["ENTRY"].split(","))
    except (KeyError, ValueError):
        raise ValueError("Error: Invalid or missing ENTRY in config file.")
    if not (0 <= entry_x < width and 0 <= entry_y < height):
        raise ValueError("Error: ENTRY coordinates are out of maze bounds.")
    entry_yx = (entry_y, entry_x)

    try:
        exit_x, exit_y = map(int, content["EXIT"].split(","))
    except (KeyError, ValueError):
        raise ValueError("Error: Invalid or missing EXIT in config file.")
    if not (0 <= exit_x < width and 0 <= exit_y < height):
        raise ValueError("Error: EXIT coordinates are out of maze bounds.")
    exit_yx = (exit_y, exit_x)

    if entry_yx == exit_yx:
        raise ValueError("Error: ENTRY and EXIT can't be the same.")

    output_filename = content.get("OUTPUT_FILE")
    if not output_filename:
        output_filename = "maze.txt"
    if ("/" in output_filename or "\\" in output_filename
            or ".." in output_filename):
        raise ValueError("Error: OUTPUT_FILE must be a simple filename, "
                         "not a path.")
    if not output_filename.endswith(".txt"):
        raise ValueError("Error: outputfile is not a '.txt'")
    if output_filename == "config.txt":
        raise ValueError("Error: OUTPUT_FILE can't have that name.")

    perfect_flag = content.get("PERFECT")
    if not perfect_flag:
        perfect = True
    else:
        val = perfect_flag.upper()
        if val == "TRUE":
            perfect = True
        elif val == "FALSE":
            perfect = False
        else:
            raise ValueError("Error: Invalid PERFECT value in config file.")

    seed = content.get("SEED")

    return (width, height, entry_yx, exit_yx, output_filename,
            perfect, seed)

def extract_paths(bin_value: int) -> list[str]:
    paths: list[str] = list()
    div: int = 1000
    while (round(div) > 0):
        if (round(bin_value / div) == 0):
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
        div /= 10
        print(bin_value, div)
    return paths

def maze_solver(matrix: list[list[int]], entry_yx: tuple[int,
                 int], exit_yx: tuple[int, int],
                 visited: list[tuple[int, int]] = list()) -> tuple[bool, str]:
    # =========================================================================
    # recursividad? que cuando se encuentre una encrucijada se vuelva a llamar
    # recibiendo las celdas ya visitadas en anteriores iteraciones y continue
    # hasta que una de las iteraciones llegue a la salida (o no queden caminos
    # posibles)
    # =========================================================================
    # por eso devuelve una tupla de bool y string; el bool indica si ha llegado 
    # a la salida y el str son las indicaciones.
    # =========================================================================
    # cuando finalmente llegue al final hacemos un append de las indicaciones
    # de esa ultima iteracion hasta que lleguemos a la primera iteracion
    # =========================================================================
    # habria que mirar como se podrian actualizar las celdas visitadas en cada
    # iteracion para que no se visiten mas de 1 vez (que en la tupla tmb
    # devuelva las celdas que se han visitado en esa iteracion?? | o hacer que
    # retorne un diccionario que indique que es cada cosa? (es una movida pq
    # habria que andar haciendo lo del cast))
    # =========================================================================
    # igual puedo controlar el valor de cada casilla, contar cuantas paredes
    # le faltan, y luego con un match-case enviar cada direccion que puede
    # tomar (o hacer una lista con cada bit que tenga un 0 (sin pared) y luego
    # recorrerla, llamando al maze solver con cada direccion que puede tomar
    # (habria que introducir la casilla siguiente como entry_yx))
    def move(coord: list[int], dir: str) -> tuple[int, int]:
        match dir:
            case "N":
                return (cast(tuple[int, int], tuple(coord[0]-1, coord[1])))
            case "W":
                return (cast(tuple[int, int], tuple(coord[0], coord[1]-1)))
            case "S":
                return (cast(tuple[int, int], tuple(coord[0]+1, coord[1])))
            case "E":
                return (cast(tuple[int, int], tuple(coord[0], coord[1]-1)))


    path: str = ""

    if (matrix[entry_yx[0]][entry_yx[1]] == 15):
        print("Couldn't find path to exit")
        return (path)
    elif (entry_yx == exit_yx):
        print("Already on the exit")
        return (path)
    curr_coord: list[int, int] = cast(list[int], list(entry_yx))
    while(curr_coord != exit_yx):
        visited.append(curr_coord)
        bin_value: int = int(f"{matrix[curr_coord[0]][curr_coord[1]]:b}")
        avl_dirs: list[str] = extract_paths(bin_value)
        if len(avl_dirs > 2):
            for i in avl_dirs:
                solved: tuple[bool, str] = maze_solver()
            



def save_to_file(filename: str, matrix: list[list[int]], entry_yx: tuple[int,
                 int], exit_yx: tuple[int, int], path: str) -> None:
    """Write the maze data to a text file in the required output format.

    The file contains the hex grid, then an empty line, then the entry
    coordinates, exit coordinates, and the shortest path as a string of
    direction letters (N, E, S, W).

    Args:
        filename: Name of the file to write.
        hexgrid: The maze grid formatted as a hex string.
        entry_yx: Entry cell as (col, row).
        exit_yx: Exit cell as (col, row).
        path: Shortest path directions, e.g. "SSEENW...".

    Returns:
        A success message string if the file was saved correctly.
    """

    all_lines: list[str] = []
    for line in matrix[1:-1]:
        hex_numbers: list[str] = []
        for num in line:
            hex_numbers.append(f"{num:X}")
        line_str = "".join(hex_numbers)
        all_lines.append(line_str)
    hex_str = "\n".join(all_lines)

    try:
        with open(filename, "w") as f:
            f.write(hex_str)
            f.write("\n\n")
            f.write(f"{entry_yx[1]},{entry_yx[0]}\n")
            f.write(f"{exit_yx[1]},{exit_yx[0]}\n")
            f.write(f"{path}")
            dict_output: dict[str, str | tuple[int, int]] = {}
            dict_output["MAZE"] = hex_str
            dict_output["ENTRY"] = cast(tuple[int,int],
                                        tuple([entry_yx[1], entry_yx[0]]))
            dict_output["EXIT"] = cast(tuple[int, int],
                                       tuple([exit_yx[1], exit_yx[0]]))
            dict_output["PATH"] = path
        print(f"Maze generated correctly!\nFile saved as: '{filename}'.")
        return (dict_output)

    except PermissionError:
        print(f"Error: Permission denied writing to maze file '{filename}'.")
        sys.exit(1)
    except Exception as e:
        print(f"Error saving file: {e}")
        sys.exit(1)


def main() -> None:
    """Entry point of the program

    It calls defined function to load config, print the options menu,
    print the maze, solve it...
    """

    (width, height, entry_yx, exit_yx, output_filename, perfect, seed
     ) = validate(load_config())
    style_lst: list[str] = [
        (Theme.ORIGINAL), (Theme.RED), (Theme.ORANGE),
        (Theme.YELLOW), (Theme.BLUE), (Theme.NEGATIVE)
        ]
    maze = MazeGenerator(width, height, seed)
    #  +1 to x and y to compensate sentinel border
    print(maze.gen_42(entry_yx, exit_yx))
    maze.generate()
    path = "ESEENEEESSSEESESSESESSSSEEEEEESES"  # maze.solver()

    solution: bool = False
    curr_style: int = 0
    dMaze: dict[str, str | tuple[int, int]] = save_to_file(output_filename,
                                                           maze.matrix,
                                                           entry_yx,
                                                           exit_yx, path)
    while True:

        printmaze(dMaze, style_lst[curr_style], solution)
        print("\n\nToggle solution (1)")
        print("Next Background (2)")
        test = input("\nMake your choice (1 / 2): ")

        match test:
            case "1":
                solution = not solution

            case "2":
                if curr_style + 1 < len(style_lst):
                    curr_style += 1
                else:
                    curr_style = 0
            case _:
                print("Unknown code")
    

if __name__ == "__main__":
    main()
