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
        print(bin_value, div)
    return paths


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


def maze_solver(matrix: list[list[int]], entry_yx: tuple[int, int],
                exit_yx: tuple[int, int], visited: list[tuple[int, int]]
                  = list()) -> tuple[bool, str, list[tuple[int, int]]]:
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
    # (habria que introducir la casilla siguiente como entry_yx)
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