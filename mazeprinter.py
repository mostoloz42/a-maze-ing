#!/usr/bin/env python3

# todavia no sabemos muy bien en que formato vamos a recibir la matriz
# de momento lo voy a hacer como si recibieramos el laberinto en hexadecimal
# (como el maze prueba)

from color_helper import Theme
from typing import cast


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


def printmaze(dict_maze: dict[str, str | tuple[int, int]], style: str,
              solution: bool) -> None:
    coords: list[int] = [0, 0]

    if (isinstance(dict_maze["MAZE"], str)):
        matrix_list = dict_maze["MAZE"].split("\n")
    path: list[tuple[int, int]] = get_path(dict_maze)

    for i in range(len(matrix_list[0]) * 2 + 1):
        print(f"{style}██{Theme.RESET}", end="")
    print("")

    for i in (matrix_list):
        line_list: list[str] = list(i)
        if (i == ""):
            return
        print(f"{style}██{Theme.RESET}", end="")

        aux_style: str = style
        for j in line_list:
            coord_tuple: tuple[int, int] = cast(tuple[int, int], tuple(coords))
            if (coord_tuple == dict_maze["ENTRY"]):
                style = Theme.START
            elif (coord_tuple == dict_maze["EXIT"]):
                style = Theme.END
            elif (solution is True and tuple(coords) in path):
                style = Theme.SOLUTION
            print(f"{style}{j} {Theme.RESET}", end="")
            style = aux_style
            if (j in "2367ABEF"):
                print(f"{style}██{Theme.RESET}", end="")
            else:
                if (solution is True and tuple(coords) in path
                    and tuple([coords[0] + 1, coords[1]]) in path): #esto da error de flake en versiones antiguas pero se supone que no hay problema ns
                    style = Theme.SOLUTION
                print(f"{style}  {Theme.RESET}", end="")
                style = aux_style
            coords[0] += 1
        coords[0] = 0
        print("")

        print(f"{style}██{Theme.RESET}", end="")
        for k in line_list:
            if (k in "4567CDEF"):
                print(f"{style}██{Theme.RESET}", end="")
            else:
                if (solution is True and tuple(coords) in path
                        and tuple([coords[0], coords[1] + 1]) in path):
                    style = Theme.SOLUTION
                print(f"{style}  {Theme.RESET}", end="")
                style = aux_style
            print(f"{style}██{Theme.RESET}", end="")
            coords[0] += 1
        print("")
        coords[0] = 0
        coords[1] += 1
