import sys
# import random
# from mazegen.generator import MazeGenerator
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

def main() -> None:
    """Entry point of the program

    It calls defined function to load config, print the options menu,
    print the maze, solve it...
    """
    load_config()
    print_maze()
