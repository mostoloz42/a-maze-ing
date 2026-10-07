#!/usr/bin/env python3

# todavia no sabemos muy bien en que formato vamos a recibir la matriz
# de momento lo voy a hacer como si recibieramos el laberinto en hexadecimal (como el maze prueba)

from color_helper import Theme

def extract_path(directions: str, entry: tuple[int, int]):
    dir_list: list[str] = list(directions)
    path: list[tuple[int, int]] = list()
    current_tile = list(entry)
    for d in dir_list:
        path.append(tuple(current_tile))
        match d:
            case "N":
                current_tile[1] -= 1
            case "S":
                current_tile[1] += 1
            case "E":
                current_tile[0] += 1
            case "W":
                current_tile[0] -= 1
    path.append(tuple(current_tile))
    return (path)

def printmaze(matrix: str, style: str,
              entry: tuple[int, int], exit: tuple[int, int],
              solution: bool) -> None:
    coords: list[str, int] = [0, 0]

    directions: str = "ESEENEEESSSEESESSESESSSSEEEEEESES"

    matrix_list = matrix.split("\n")
    path: list[tuple[int, int]] = extract_path(directions, entry)

    for l in range(len(matrix_list[0]) * 2 +1):
        print(f"{style}██{Theme.RESET}", end="")
    print("")

    for i in (matrix_list):
        line_list: list[str] = list(i)
        if (i == ""):
            return
        print(f"{style}██{Theme.RESET}", end="")

        aux_style: str = style
        for j in line_list:
            
            if (coords[0] == entry[0] and coords[1] == entry[1]):
                style = Theme.START
            elif(coords[0] == exit[0] and coords[1] == exit[1]):
                style = Theme.END
            elif(solution == True and tuple(coords) in path):
                style = Theme.SOLUTION
            print(f"{style}  {Theme.RESET}", end="")
            style = aux_style

            if (j in ["2", "3", "6", "7", "a", "b", "e", "f"]):
                print(f"{style}██{Theme.RESET}", end="")
            else:
                if (solution == True and tuple(coords) in path and 
                    tuple([coords[0]+1, coords[1]]) in path):
                    style = Theme.SOLUTION
                print(f"{style}  {Theme.RESET}", end="")
                style = aux_style
            coords[0] += 1
        coords [0] = 0
        print("")

        print(f"{style}██{Theme.RESET}", end="")
        for k in line_list:
            if (k in ["4", "5", "6", "7", "c", "d", "e", "f"]):
                print(f"{style}██{Theme.RESET}", end="")
            else:
                if (solution == True and tuple(coords) in path and
                    tuple([coords[0], coords[1]+1]) in path):
                    style = Theme.SOLUTION
                print(f"{style}  {Theme.RESET}", end="")
                style = aux_style
            print(f"{style}██{Theme.RESET}", end="")
            coords[0] += 1
        print("")
        coords[0] = 0
        coords[1] += 1



if __name__ == "__main__":
    # matrix = ("9139551111555515515395153\n" + "ac2a9102829113855692c3a92\n" +
            #   "ac2a9102829113855692c3a92\n" + "814402aac42ac2a9138452a86\n" +
            #   "a8116aa8552812c0028138683\n" + "868696845142a8386846c6942\n" +
            #   "81294143943a8284529553812\n" + "8446943a852c2c4512a95286a\n" +
            #   "a951292c2f816fffaac296852\n" + "8416c2852fc4157f829285452\n" +
            #   "81453ac56fffafff86aa8153a\n" + "84112813913fafd503c2ac102\n" +
            #   "812a82ac6c2fafffac54692aa\n" + "aaaaa8453943c111413956aaa\n" +
            #   "8682c453c43c3c6c3a82916c2\n" + "83ac111451692915286a86956\n" +
            #   "82c386815416c4292a9685693\n" + "829429681141138444294552a\n" +
            #   "ac69443aa83aa841392c39382\n" + "839453a82c46845682812aa82\n" +
            #   "c44556c6c555455546c446c46\n")

    matrix = ("97a\na96\nac3\naba\nc2a\nd46")
    printmaze(matrix)