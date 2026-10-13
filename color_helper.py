class Theme:
    ORIGINAL: dict[str, str] = {"BACK": "\033[47m", "FORE": "\033[30m",
                                "FORTYTWO": "\033[48;2;160;160;160m"}
    RED: dict[str, str] = {"BACK": "\033[101m", "FORE": "\033[31m",
                           "FORTYTWO": "\033[48;2;255;86;67m"}
    ORANGE: dict[str, str] = {"BACK": "\033[48;2;255;170;85m",
                              "FORE": "\033[38;2;255;128;0m",
                              "FORTYTWO": "\033[48;2;255;193;130m"}
    YELLOW: dict[str, str] = {"BACK": "\033[103m", "FORE": "\033[33m",
                              "FORTYTWO": "\033[48;2;255;255;130m"}
    BLUE: dict[str, str] = {"BACK": "\033[104m", "FORE": "\033[34m",
                            "FORTYTWO": "\033[48;2;107;160;224m"}
    NEGATIVE: dict[str, str] = {"BACK": "\033[40m", "FORE": "\033[37m",
                                "FORTYTWO": "\033[48;2;160;160;160m"}
    RESET: str = ("\033[0m")
    SOLUTION: str = ("\033[42m")
    START: str = ("\033[46m")
    END: str = ("\033[45m")
