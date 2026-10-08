
# class Fore():
# 	BLACK  : str  = '\033[30m'
# 	RED    : str  = '\033[31m'
# 	GREEN  : str  = '\033[32m'
# 	YELLOW : str  = '\033[33m'
# 	BLUE   : str  = '\033[34m'
# 	MAGENTA: str  = '\033[35m'
# 	CYAN   : str  = '\033[36m'
# 	WHITE  : str  = '\033[37m'
# 	RESET  : str  = '\033[39m'
# 	ORANGE : str  = '\033[38;2;255;128;0m'

# 	LIGHTBLACK_EX   : str = '\033[90m'
# 	LIGHTRED_EX     : str = '\033[91m'
# 	LIGHTGREEN_EX   : str = '\033[92m'
# 	LIGHTYELLOW_EX  : str = '\033[93m'
# 	LIGHTBLUE_EX    : str = '\033[94m'
# 	LIGHTMAGENTA_EX : str = '\033[95m'
# 	LIGHTCYAN_EX    : str = '\033[96m'
# 	LIGHTWHITE_EX   : str = '\033[97m'
# 	LIGHTORANGE		: str = '\033[38;2;255;193;130m'


# class Back():
# 	BLACK  : str  = '\033[40m'
# 	RED    : str  = '\033[41m'
# 	GREEN  : str  = '\033[42m'
# 	YELLOW : str  = '\033[43m'
# 	BLUE   : str  = '\033[44m'
# 	MAGENTA: str  = '\033[45m'
# 	CYAN   : str  = '\033[46m'
# 	WHITE  : str  = '\033[47m'
# 	RESET  : str  = '\033[49m'
# 	ORANGE : str  = '\033[48;2;255;128;0m'

# 	LIGHTBLACK_EX   : str = '\033[100m'
# 	LIGHTRED_EX     : str = '\033[101m'
# 	LIGHTGREEN_EX   : str = '\033[102m'
# 	LIGHTYELLOW_EX  : str = '\033[103m'
# 	LIGHTBLUE_EX    : str = '\033[104m'
# 	LIGHTMAGENTA_EX : str = '\033[105m'
# 	LIGHTCYAN_EX    : str = '\033[106m'
# 	LIGHTWHITE_EX   : str = '\033[107m'
# 	LIGHTORANGE		: str = '\033[48;2;255;193;130m'

# si queremos poner el fondo oscuro y la pared clara seria restarle 10 al fondo
# y sumarle 10 al texto la primera parte es el fondo y la segunda el texto
# igual seria mejor hacerlo con tuplas o diccionarios??

# diccionario:
# 	ORIGINAL:   dict[str, str] = {"BACK": "\033[47m", "FORE": "\033[30m"}
# 	RED:        dict[str, str] = {"BACK": "\033[101m", "FORE": "\033[31m"}
# 	ORANGE:     dict[str, str] = {"BACK": "\033[48;2;255;193;130m",
# 								  "FORE": "\033[38;2;255;128;0m"}
# 	YELLOW:     dict[str, str] = {"BACK": "\033[103m", "FORE": "\033[33m"}
# 	GREEN:      dict[str, str] = {"BACK": "\033[102m", "FORE": "\033[32m"}
# 	CYAN:       dict[str, str] = {"BACK": "\033[106m", "FORE": "\033[36m"}
# 	BLUE:       dict[str, str] = {"BACK": "\033[104m", "FORE": "\033[34m"}
# 	MAGENTA:    dict[str, str] = {"BACK": "\033[105m", "FORE": "\033[35m"}
# 	NEGATIVE:   dict[str, str] = {"BACK": "\033[40m", "FORE": "\033[37m", "SOLUTION"}
# 	RESET:      str = ("\033[0m")

class Theme:
    ORIGINAL:   str = ("\033[47m\033[30m")
    RED:        str = ("\033[101m\033[31m")
    ORANGE:     str = ("\033[48;2;255;193;130m\033[38;2;255;128;0m")
    YELLOW:     str = ("\033[103m\033[33m")
    BLUE:       str = ("\033[104m\033[34m")
    NEGATIVE:   str = ("\033[40m\033[37m")
    RESET:      str = ("\033[0m")
    SOLUTION:	str = ("\033[42m")  # color de la solucion
    START:      str = ("\033[46m")  # la entrada va a ser de este color
    END:    	str = ("\033[45m")  # la salida va a ser de este color
