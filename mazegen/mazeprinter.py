#!/usr/bin/env python3

from color_helper import Theme
from typing import cast
from time import sleep


def get_path(dMaze: dict[str, str | tuple[int, int]]) -> list[tuple[int, int]]:
    """ Calculates which coordinates of the maze are part of the solution

        Args:
            dMaze: A dictionary containing the maze, the entry coordinates,
            the exit coordinates and the directions from the solution path

        Returns:
            A list of the coordinates which are part of the solution
    """

    if (isinstance(dMaze["PATH"], str)):
        dir_list: list[str] = list(dMaze["PATH"])
    path: list[tuple[int, int]] = list()

    if (isinstance(dMaze["ENTRY"], tuple)):
        current_tile: list[int] = list(dMaze["ENTRY"])
    for d in dir_list:
        path.append(cast(tuple[int, int], tuple(current_tile)))
        match d:
            case "N":
                current_tile[1] -= 1
            case "S":
                current_tile[1] += 1
            case "E":
                current_tile[0] += 1
            case "W":
                current_tile[0] -= 1
    path.append(cast(tuple[int, int], tuple(current_tile)))
    return (path)


def MazePrinter(dict_maze: dict[str, str | tuple[int, int]],
              style: dict[str, str],
              solution: bool) -> None:
    """ Prints the maze it receives by checking the hex values from the maze
        output file

        Args:
            dict_maze: A dictionary containing the maze, the entry coordinates,
            the exit coordinates and the directions from the solution path
            style: in which colors we need to print the maze
            solution: a boolean representing whether the solution needs to be
            shown or not
    """
    coords: list[int] = [0, 0]

    if (isinstance(dict_maze["MAZE"], str)):
        matrix_list = dict_maze["MAZE"].split("\n")
    path: list[tuple[int, int]] = get_path(dict_maze)

    speed: float = 0.002
    if(len(matrix_list[0]) * 2 + 1 >= 90):
        speed = 0.0005

    for i in range(len(matrix_list[0]) * 2 + 1):
        print(f"{style["FORE"]}██", end="", flush=True)
        sleep(speed)
    print(Theme.RESET)

    for line in (matrix_list):
        line_list: list[str] = list(line)
        if (line == ""):
            return
        print(f"{style["FORE"]}██{Theme.RESET}", end="", flush=True)
        sleep(speed)
        aux_style: str = style["FORE"] + style["BACK"]
        for j in line_list:
            coord_tuple: tuple[int, int] = cast(tuple[int, int], tuple(coords))
            if (coord_tuple == dict_maze["ENTRY"]):
                aux_style = Theme.START
            elif (coord_tuple == dict_maze["EXIT"]):
                aux_style = Theme.END
            elif (solution is True and tuple(coords) in path):
                aux_style = Theme.SOLUTION
            elif (j == "F"):
                aux_style += style["FORTYTWO"]
            print(f"{aux_style}  ", end="", flush=True)
            sleep(speed)
            aux_style = style["FORE"] + style["BACK"]
            if (j in "2367ABEF"):
                print(f"{aux_style}██", end="", flush=True)
                sleep(speed)
            else:
                if (solution is True and tuple(coords) in path
                        and tuple([coords[0] + 1, coords[1]]) in path):
                    aux_style = Theme.SOLUTION
                print(f"{aux_style}  ", end="", flush=True)
                sleep(speed)
                aux_style = style["FORE"] + style["BACK"]
            coords[0] += 1
        coords[0] = 0
        print(Theme.RESET)

        print(f"{aux_style}██", end="", flush=True)
        sleep(speed)
        for k in line_list:
            if (k in "4567CDEF"):
                print(f"{aux_style}██", end="", flush=True)
                sleep(speed)
            else:
                if (solution is True and tuple(coords) in path
                        and tuple([coords[0], coords[1] + 1]) in path):
                    aux_style = Theme.SOLUTION
                print(f"{aux_style}  ", end="", flush=True)
                aux_style = style["FORE"] + style["BACK"]
            print(f"{aux_style}██", end="", flush=True)
            sleep(speed)
            coords[0] += 1
        print(Theme.RESET)
        coords[0] = 0
        coords[1] += 1
