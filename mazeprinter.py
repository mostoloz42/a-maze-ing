#!/usr/bin/env python3

# todavia no sabemos muy bien en que formato vamos a recibir la matriz
# de momento lo voy a hacer como si recibieramos el laberinto en hexadecimal (como el maze prueba)
def printmaze(matrix: str) -> None:
    matrix_list = matrix.split("\n")
    for l in range(len(matrix_list[0]) * 2 +1):
        print("██", end="")
    print("")

    for i in (matrix_list):
        line_list: list[str] = list(i)
        print("██", end="")

        for j in line_list:
            print("  ", end="")
            if (j in ["2", "3", "6", "7", "a", "b", "e", "f"]):
                print("██", end="")
            else:
                print("  ", end="")
        print("")

        print("██", end="")
        for k in line_list:
            print("  ", end="")
            if (k in ["4", "5", "6", "7", "c", "d", "e", "f"]):
                print("██", end="")
            else:
                print("  ", end="")
        print("")

    for l in range(len(matrix_list[0]) * 2 +1):
        print("██", end="")



if __name__ == "__main__":
    matrix = ("9139551111555515515395153\n" + "ac2a9102829113855692c3a92\n" +
              "ac2a9102829113855692c3a92\n" + "814402aac42ac2a9138452a86\n" +
              "a8116aa8552812c0028138683\n" + "868696845142a8386846c6942\n" +
              "81294143943a8284529553812\n" + "8446943a852c2c4512a95286a\n" +
              "a951292c2f816fffaac296852\n" + "8416c2852fc4157f829285452\n" +
              "81453ac56fffafff86aa8153a\n" + "84112813913fafd503c2ac102\n" +
              "812a82ac6c2fafffac54692aa\n" + "aaaaa8453943c111413956aaa\n" +
              "8682c453c43c3c6c3a82916c2\n" + "83ac111451692915286a86956\n" +
              "82c386815416c4292a9685693\n" + "829429681141138444294552a\n" +
              "ac69443aa83aa841392c39382\n" + "839453a82c46845682812aa82\n" +
              "c44556c6c555455546c446c46\n")
    printmaze(matrix)