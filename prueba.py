#!usr/bin/env python3

from color_helper import Theme

if __name__ == "__main__":
	style_lst : list[str] = [
		(Theme.ORIGINAL), (Theme.RED), (Theme.ORANGE), (Theme.YELLOW),
		(Theme.CYAN), (Theme.BLUE), (Theme.MAGENTA), (Theme.NEGATIVE)
		

	]
	curr_style: int = 0
	mode = input("Modo cuadrados (1) / Modo lineas (cualquier otro)")
	while True:
		print("")

		if mode == "1":
			print(f"{style_lst[curr_style]}██████████████{Theme.RESET}")
			print(f"{style_lst[curr_style]}██00xx00██0S██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██xx██████xx██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██00██00xx00██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██xx██xx██████{Theme.RESET}")
			print(f"{style_lst[curr_style]}██00██00xx00██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██xx██████xx██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██00██00██0E██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██xx██xx██xx██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██00xx00██00██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██████xx██xx██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██00xx00xx00██{Theme.RESET}")
			print(f"{style_lst[curr_style]}██████████████{Theme.RESET}")

		else:
			print(f"{style_lst[curr_style]}_______{Theme.RESET}")
			print(f"{style_lst[curr_style]}|  _|S|{Theme.RESET}")
			print(f"{style_lst[curr_style]}| | __|{Theme.RESET}")
			print(f"{style_lst[curr_style]}| |_  |{Theme.RESET}")
			print(f"{style_lst[curr_style]}| | | |{Theme.RESET}")
			print(f"{style_lst[curr_style]}| | |E|{Theme.RESET}")
			print(f"{style_lst[curr_style]}| | | |{Theme.RESET}")
			print(f"{style_lst[curr_style]}|_____|{Theme.RESET}")

			# print(f"{style_lst[curr_style]}\033[4m       {Theme.RESET}")
			# print(f"{style_lst[curr_style]}|  \033[4m \033[4:0m|S|{Theme.RESET}")
			# print(f"{style_lst[curr_style]}| |·\033[4m·\033[4:0m\033[4m·\033[4:0m|{Theme.RESET}")
			# print(f"{style_lst[curr_style]}| |\033[4m·\033[4:0m··|{Theme.RESET}")
			# print(f"{style_lst[curr_style]}| | |·|{Theme.RESET}")
			# print(f"{style_lst[curr_style]}| | |E|{Theme.RESET}")
			# print(f"{style_lst[curr_style]}| | | |{Theme.RESET}")
			# print(f"{style_lst[curr_style]}|\033[4m     \033[4:0m|{Theme.RESET}")

		test = input("\nNext Background (2): ")
		
		match test:
			case "2":
				if curr_style + 1 < len(style_lst):
					curr_style += 1
				else:
					curr_style = 0
			case _:
				print("Unknown code")
