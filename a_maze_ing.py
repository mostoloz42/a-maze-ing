#! /usr/bin/env python3

import sys
from typing import cast
from color_helper import Theme
from mazeprinter import maze_printer
from mazegen import maze_solver, MazeGenerator


def exit_error(message: str) -> None:
    """Print an error message to stderr and terminate the program.

    This utility centralizes error handling across the application, ensuring
    all diagnostic outputs are cleanly directed to the standard error stream
    before performing a hard exit with an unsuccessful code.

    Args:
        message: The descriptive error message to display.
    """
    print(f"\nError: {message}\n")
    sys.exit(1)


def load_config() -> dict[str, str]:
    """Read configuration file, validate it and return data as a dictionary.

    Since each line in the file must follow the KEY=VALUE format it could be
    easily parsed. Lines starting with '#' are treated as comments.
    If a key appears more than once, or the format is wrong, the program exits.

    Returns:
        A dictionary with all the data needed to paint the maze as pairs key,
        value, both in str format.
    """

    if len(sys.argv) != 2:
        exit_error("You should provide 1 and only 1 parameter, the config.\n"
                   "\tExample: a_maze_ing.py config.txt")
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
                            exit_error(f"Duplicate parameter '{key}' in "
                                       "configuration file.")
                        content[key] = value.strip()
                    else:
                        exit_error("Invalid configuration format:"
                                   f"'{stripped_line}'")
    except FileNotFoundError:
        exit_error(f"Configuration file '{sys.argv[1]}' not found.")
    except PermissionError:
        exit_error("Permission denied reading configuration file "
                   f"'{sys.argv[1]}'.")
    return content


def validate(content: dict[str, str]) -> tuple[int, int, tuple[int, int],
                                               tuple[int, int], str, bool,
                                               str | None]:

    """Check that config values are valid and return them as usable types.

    Reads the raw string dictionary from load_config and converts each value
    to its proper type (int, bool, tuple...). Exit and show a clear error
    message if any value is missing, has the wrong type, or is out of range.
    This function doesn't check if entry and exit points are in the 42
    pattern. That will be checked later when we create the matrix of data.

    Args:
        content: Raw config dictionary with string keys and values.

    Returns:
        A tuple with: width, height, entry_yx (row, col), exit_yx (row, col),
        output filename, perfect flag, seed string.

    Exit with error:
        If any config value is invalid or missing.
    """

    try:
        width = int(content["WIDTH"])
    except (KeyError, ValueError):
        exit_error("Invalid or missing WIDTH in config file.")
    try:
        height = int(content["HEIGHT"])
    except (KeyError, ValueError):
        exit_error("Invalid or missing HEIGHT in config file.")
    if width > 60 or height > 25:
        exit_error("Maximum dimensions are WIDTH=60 and HEIGHT=25.")
    if width < 5 or height < 5:
        exit_error("Minimum dimensions are 5x5.")

    try:
        entry_x, entry_y = map(int, content["ENTRY"].split(","))
    except (KeyError, ValueError):
        exit_error("Invalid or missing ENTRY in config file.")
    if not (0 <= entry_x < width and 0 <= entry_y < height):
        exit_error("ENTRY coordinates are out of maze bounds.")
    entry_yx = (entry_y, entry_x)

    try:
        exit_x, exit_y = map(int, content["EXIT"].split(","))
    except (KeyError, ValueError):
        exit_error("Invalid or missing EXIT in config file.")
    if not (0 <= exit_x < width and 0 <= exit_y < height):
        exit_error("EXIT coordinates are out of maze bounds.")
    exit_yx = (exit_y, exit_x)

    if entry_yx == exit_yx:
        exit_error("ENTRY and EXIT can't be the same.")

    output_filename = content.get("OUTPUT_FILE")
    if not output_filename:
        output_filename = "maze.txt"
    if ("/" in output_filename or "\\" in output_filename
            or ".." in output_filename):
        exit_error("OUTPUT_FILE must be a simple filename, not a path.")
    if not output_filename.endswith(".txt"):
        exit_error("outputfile is not a '.txt'")
    if output_filename == "config.txt":
        exit_error("OUTPUT_FILE can't have that name.")

    perfect_flag = content.get("PERFECT")
    if not perfect_flag:
        perfect = False
    else:
        val = perfect_flag.upper()
        if val == "TRUE":
            perfect = True
        elif val == "FALSE":
            perfect = False
        else:
            exit_error("Invalid PERFECT value in config file.")

    seed = content.get("SEED")

    return (width, height, entry_yx, exit_yx, output_filename,
            perfect, seed)


def save_to_file(file: str, matrix: list[list[int]], entry_yx: tuple[int, int],
                 exit_yx: tuple[int, int]) -> dict[str, str | tuple[int, int]]:
    """Write the maze data to a text file in the required output format.

    The file contains the hex grid, then an empty line, then the entry
    coordinates, exit coordinates, and the shortest path as a string of
    direction letters (N, E, S, W).

    Args:
        file: Name of the file to write.
        matrix: The maze grid formatted as a bidimensional list.
        entry_yx: Entry cell as (row, col).
        exit_yx: Exit cell as (row, col).

    Returns:
        A dictionary containing all the info needed to print the maze.
    """
    solution: tuple[bool, str]
    all_lines: list[str] = []
    for line in matrix:
        hex_numbers: list[str] = []
        for num in line:
            hex_numbers.append(f"{num:X}")
        line_str = "".join(hex_numbers)
        all_lines.append(line_str)
    hex_str = "\n".join(all_lines)

    try:
        with open(file, "w") as f:
            f.write(hex_str)
            f.write("\n\n")
            f.write(f"{entry_yx[1]},{entry_yx[0]}\n")
            f.write(f"{exit_yx[1]},{exit_yx[0]}\n")

            solution = maze_solver(matrix, entry_yx, exit_yx)
            if (not solution[0]):
                exit_error("Couldn't find a solution")
            f.write(f"{solution[1]}")

            dict_output: dict[str, str | tuple[int, int]] = {}
            dict_output["MAZE"] = hex_str
            dict_output["ENTRY"] = cast(tuple[int, int],
                                        tuple([entry_yx[1], entry_yx[0]]))
            dict_output["EXIT"] = cast(tuple[int, int],
                                       tuple([exit_yx[1], exit_yx[0]]))
            dict_output["PATH"] = solution[1]
        print(f"Maze generated correctly!\nFile saved as: '{file}'.")

    except PermissionError:
        exit_error(f"Permission denied writing to maze file '{file}'.")
    except Exception as e:
        exit_error(f"Saving file: {e}")

    return (dict_output)


def generate_all() -> dict[str, str | tuple[int, int]]:
    """Generate the maze, save its file, and return the display configuration.

    Loads the configuration file via load_config, validates the variables,
    initializes the MazeGenerator, applies the dead-ends filter if required,
    and delegates the file serialization to save_to_file.

    Returns:
        A dictionary containing the maze hex string, entry/exit coordinates,
        and the solved path string.
    """

    (width, height, entry_yx, exit_yx, output_filename, perfect,
        seed) = validate(load_config())
    maze = MazeGenerator(width, height, seed)
    print("\033[2J\033[H", end="", flush=True)
    print(maze.gen_42(entry_yx, exit_yx))
    maze.generate()
    if perfect is False:
        maze.no_dead_ends()
    return save_to_file(output_filename, maze.matrix, entry_yx, exit_yx)


def main() -> None:
    """Entry point of the program

    Manages the main interactive loop allowing the user to generate new mazes,
    toggle the shortest path solution, and switch between color themes.
    """

    style_lst: list[dict[str, str]] = [
        Theme.ORIGINAL, Theme.RED, Theme.ORANGE,
        Theme.YELLOW, Theme.BLUE, Theme.NEGATIVE
    ]
    solution: bool = False
    curr_style: int = 0
    dMaze: dict[str, str | tuple[int, int]] = generate_all()

    try:
        while True:
            print("\033[5;1H", end="", flush=True)
            maze_printer(dMaze, style_lst[curr_style], solution)
            print("\n\n(1) Generate a new maze)   ||   (2) Toggle solution   "
                  "||   (3) Next color theme   ||   (Any other key) Exit ")
            choice = input("Choice (1 | 2 | 3 | _): ")

            match choice:
                case "1":
                    solution = False
                    dMaze = generate_all()
                case "2":
                    solution = not solution
                case "3":
                    if curr_style + 1 < len(style_lst):
                        curr_style += 1
                    else:
                        curr_style = 0
                case _:
                    print("\nBye!\n")
                    return

    except KeyboardInterrupt:
        print("\nKeyboard Interruption detected, the program will close now\n")


if __name__ == "__main__":
    main()
