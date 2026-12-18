import curses
import numpy as np


def main_menu(stdscr) :
    menu = [
        ["","Menu : \n"],
        ["*", " Continue"],
        [" ", " New game"],
        [" ", " Choose Level"],
        [" ", " Controls"],
        [" ", " Quit \n"]
    ]

    stdscr.clear()

    curseur = 1
    for x in range(len(menu)) :
        stdscr.addstr(x, 0, menu[x][0] + menu[x][1])
    stdscr.refresh()
    while True :

        curses.flushinp()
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
            return "Choose Level"
        elif curseur == 4 and key in [curses.KEY_RIGHT, 10]:
            return "Controls"
        elif curseur == 5 and key in [curses.KEY_RIGHT, 10]:
            return "Quit"


def level_chooser(stdscr, levels: dict) -> int:
    menu = [
        ["","Levels : \n"],
    ]

    for level in levels:
        if level % 2 != 0:
            menu.append([" ", " Level "+str(np.ceil(level/2))])

    stdscr.clear()

    curseur = 1
    menu[curseur][0] = "*"
    for x in range(len(menu)) :
        stdscr.addstr(x, 0, menu[x][0] + menu[x][1])
    stdscr.refresh()
    while True :

        curses.flushinp()
        key = stdscr.getch()

        if key == 27:
            return 1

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
        elif key in [curses.KEY_RIGHT, 10]:
            return curseur


def controls(stdscr) -> None:
    menu = [
        "In menus : ",
        " Move cursor up : UP arrow or 'z'",
        " Move cursor down: DOWN arrow or 's'",
        " Select option : Enter or RIGHT arrow",
        " Quit the game : ESC key",
        "",
        "In text maps : ",
        " Proceed to next level : any arrow key or Enter or 'z', 'q', 's' or 'd'",
        "",
        "In levels : ",
        " Move up : UP arrow or 'z'",
        " Move down : DOWN arrow or 's'",
        " Move left : LEFT arrow or 'q'",
        " Move right : RIGHT arrow or 'd'",
        "",
        "Any time : ",
        " exit to main menu: ESC key",
        "",
        "Press ESC or Enter to exit.\n"
    ]

    stdscr.clear()

    for x in range(len(menu)) :
        stdscr.addstr(x, 0, menu[x])
    stdscr.refresh()

    while True :

        curses.flushinp()
        key = stdscr.getch()

        if key == 27 or key == 10:
            return
