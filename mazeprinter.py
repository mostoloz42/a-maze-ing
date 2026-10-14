#!/usr/bin/env python3

# todavia no sabemos muy bien en que formato vamos a recibir la matriz
# de momento lo voy a hacer como si recibieramos el laberinto en hexadecimal
# (como el maze prueba)

from color_helper import Theme
from typing import cast
from time import sleep


def get_path(dMaze: dict[str, str | tuple[int, int]]) -> list[tuple[int, int]]:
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


def printmaze(dict_maze: dict[str, str | tuple[int, int]],
              style: dict[str, str],
              solution: bool) -> None:
    coords: list[int] = [0, 0]

    if (isinstance(dict_maze["MAZE"], str)):
        matrix_list = dict_maze["MAZE"].split("\n")
    path: list[tuple[int, int]] = get_path(dict_maze)

    for i in range(len(matrix_list[0]) * 2 + 1):
        print(f"{style["FORE"]}██", end="", flush=True)
        sleep(0.001)
    print(Theme.RESET)

    for line in (matrix_list):
        line_list: list[str] = list(line)
        if (line == ""):
            return
        print(f"{style["FORE"]}██{Theme.RESET}", end="", flush=True)
        sleep(0.001)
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
            sleep(0.001)
            aux_style = style["FORE"] + style["BACK"]
            if (j in "2367ABEF"):
                print(f"{aux_style}██", end="", flush=True)
                sleep(0.001)
            else:
                if (solution is True and tuple(coords) in path
                        and tuple([coords[0] + 1, coords[1]]) in path):
                    aux_style = Theme.SOLUTION
                print(f"{aux_style}  ", end="", flush=True)
                sleep(0.001)
                aux_style = style["FORE"] + style["BACK"]
            coords[0] += 1
        coords[0] = 0
        print(Theme.RESET)

        print(f"{aux_style}██", end="", flush=True)
        sleep(0.001)
        for k in line_list:
            if (k in "4567CDEF"):
                print(f"{aux_style}██", end="", flush=True)
                sleep(0.001)
            else:
                if (solution is True and tuple(coords) in path
                        and tuple([coords[0], coords[1] + 1]) in path):
                    aux_style = Theme.SOLUTION
                print(f"{aux_style}  ", end="", flush=True)
                aux_style = style["FORE"] + style["BACK"]
            print(f"{aux_style}██", end="", flush=True)
            sleep(0.001)
            coords[0] += 1
        print(Theme.RESET)
        coords[0] = 0
        coords[1] += 1
