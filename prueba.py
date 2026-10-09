#!usr/bin/env python3

from color_helper import Theme
from mazeprinter import printmaze
from typing import cast


def parse_output() -> dict[str, str | tuple[int, int]]:
    reader = open("output_maze.txt", "r")
    text: str = reader.read()
    reader.close()
    line_list: list[str] = text.split("\n")
    output_dict: dict[str, str | tuple[int, int]] = {}
    matrix: str = ""
    i: int = 0

    while (i < len(line_list) and line_list[i] != ""):
        char_list: list[str] = list(line_list[i])
        for j in char_list:
            if (j not in "0123456789ABCDEF"):
                raise Exception("Non valid output file:",
                                "Unrecognized characters in maze")
            matrix += j
        matrix += "\n"
        i += 1
    output_dict["MAZE"] = matrix
    while (line_list[i] == "" and i < len(line_list)):
        i += 1
    if (i >= len(line_list)):
        raise Exception("Non valid output file: missing parameters")
    output_dict["ENTRY"] = cast(tuple[int, int],
                                tuple([int(x) for x in
                                       line_list[i].split(",")]))
    i += 1
    output_dict["EXIT"] = cast(tuple[int, int],
                               tuple([int(x) for x in
                                      line_list[i].split(",")]))
    i += 1
    output_dict["PATH"] = line_list[i]
    return (output_dict)


if __name__ == "__main__":
    try:
        style_lst: list[str] = [
            (Theme.ORIGINAL), (Theme.RED), (Theme.ORANGE),
            (Theme.YELLOW), (Theme.BLUE), (Theme.NEGATIVE)
        ]

        matrix = ("9139551111555515515395153\n" + "ac2a9102829113855692c3a92\n" +
                  "814402aac42ac2a9138452a86\n" + "a8116aa8552812c0028138683\n" +
                  "868696845142a8386846c6942\n" + "81294143943a8284529553812\n" +
                  "8446943a852c2c4512a95286a\n" + "a951292c2f816fffaac296852\n" +
                  "8416c2852fc4157f829285452\n" + "81453ac56fffafff86aa8153a\n" +
                  "84112813913fafd503c2ac102\n" + "812a82ac6c2fafffac54692aa\n" +
                  "aaaaa8453943c111413956aaa\n" + "8682c453c43c3c6c3a82916c2\n" +
                  "83ac111451692915286a86956\n" + "82c386815416c4292a9685693\n" +
                  "829429681141138444294552a\n" + "ac69443aa83aa841392c39382\n" +
                  "839453a82c46845682812aa82\n" + "c44556c6c555455546c446c46\n")
    
        # matrix = ("97a\na96\nac3\naba\nc2a\nd46")
    
        solution: bool = False
        curr_style: int = 0
        while True:
            print("")

            dict_maze: dict[str, str | tuple[int, int]] = parse_output()
            printmaze(dict_maze, style_lst[curr_style], solution)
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

    except Exception as e:
        print("Caught unexpected Exception:", e)
