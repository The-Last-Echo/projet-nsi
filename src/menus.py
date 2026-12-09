import curses


def main_menu(stdscr) :
    menu = [
        ["","Menu : \n"],
        ["*", " Continue"],
        [" ", " New game"],
        [" ", " Quit \n"]
    ]

    stdscr.clear()

    curseur = 1
    for x in range(len(menu)) :
        stdscr.addstr(x, 0, menu[x][0] + menu[x][1])
    stdscr.refresh()
    while True :

        key = stdscr.getch()

        if key == 27:
            return "Quit"

        if key in [curses.KEY_DOWN, ord("s")] :
            if curseur < len(menu)-1:
                menu[curseur][0] = " "
                curseur += 1
                menu[curseur][0] = "*"
                stdscr.clear()
                for x in range(len(menu)) :
                    stdscr.addstr(x, 0, menu[x][0] + menu[x][1])
                stdscr.refresh()

        elif key in [curses.KEY_UP, ord("z")] :
            if curseur > 1 :
                menu[curseur][0] = " "
                curseur -= 1
                menu[curseur][0] = "*"
                stdscr.clear()
                for x in range(len(menu)) :
                    stdscr.addstr(x, 0, menu[x][0] + menu[x][1])
                stdscr.refresh()
        elif curseur == 1 and key in [curses.KEY_RIGHT, 10]:
            return "Continue"
        elif curseur == 2 and key in [curses.KEY_RIGHT, 10]:
            return "New game"
        elif curseur == 3 and key in [curses.KEY_RIGHT, 10]:
            return "Quit"
