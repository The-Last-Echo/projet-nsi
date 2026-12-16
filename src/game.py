from copy import deepcopy  # noqa: I001
import curses
import time
import random
import csv
import numpy as np

import levels
import menus


current_level = 1
game_map = deepcopy(levels.levels[current_level])
frames_between_shots: int = 4
frames_before_next_shot: int = frames_between_shots
enemy_colors: dict[str, int] = {}


def save(map: list)-> None:
	with open(file="./save/save_map.csv", mode="w", newline="") as csvfile:
		writer = csv.writer(csvfile)

		writer.writerows(map)


def load_last_save() -> list[list[str]]:
	with open(file="./save/save_map.csv", newline="") as csvfile:
		reader = csv.reader(csvfile)
		map: list = []
		for row in reader:
			map.append(list(row))
		return map


def get_player_position(game_map) -> tuple[int, int]: #find the player position on the map
    for y in range(len(game_map)):
        for x in range(len(game_map[y])):
            if game_map[y][x] == " P ":
                return (x, y)
    return (0, 0)


def get_portal_position(game_map) -> tuple[int, int]: #find the player position on the map
    for y in range(len(game_map)):
        for x in range(len(game_map[y])):
            if game_map[y][x] == " O ":
                return (x, y)
    return (0, 0)


def get_enemy_positions(game_map: list, ennemy_type: str) -> list[tuple[int, int]]: #find all enemy of the given type positions on the map
    enemies: list = []

    for y in range(len(game_map)):
        for x in range(len(game_map[y])):
            if game_map[y][x] == ennemy_type:
                enemies.append((x, y))

    return enemies


def init_enemy_colors() -> dict[str, int]:
    if not curses.has_colors():
        return {}

    try:
        curses.start_color()
        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_BLUE, curses.COLOR_BLACK)
        curses.init_pair(5, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(6, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    except curses.error:
        return {}

    return {
        " G ": curses.color_pair(1),
        " D ": curses.color_pair(2),
        " P ": curses.color_pair(3),
        " E ": curses.color_pair(3),
        " O ": curses.color_pair(3),
        " T ": curses.color_pair(4),
        " t ": curses.color_pair(5),
        " ^ ": curses.color_pair(6),
        " > ": curses.color_pair(6),
        " v ": curses.color_pair(6),
        " < ": curses.color_pair(6)
    }


def get_new_pos(x, y, direction) -> tuple[int, int]: #return the block in the direction of the player
    if direction == "up":
        y -= 1
    elif direction == "right":
        x += 1
    elif direction == "down":
        y += 1
    elif direction == "left":
        x -= 1

    return (x, y)


def check_new_pos(map, new_pos)-> str: #check what happens when the player touches a block
    tile: str = map[new_pos[1]][new_pos[0]]

    if tile == " . ":
        return "empty"
    elif tile == " G " or tile == " D " or tile == " ^ " or tile == " > " or tile == " v " or tile == " < " or tile == " T " or tile == " t ":
        return "ennemy"
    elif tile == " P ":
        return "player"
    elif tile == " O ":
        return "portal"
    elif tile == " E ":
        return "win"

    return "blocked"


def move_enemies(game_map: list) -> bool: #move all enemies
    caught_player: bool = move_guards(game_map)
    if caught_player:
        return True

    caught_player = move_dogs(game_map)
    if caught_player:
        return True

    caught_player = move_projectiles(game_map) #the projectiles are moved before the turrets shoot so they dont move immediately after spawning
    if caught_player:
        return True

    if frames_before_next_shot == 0:
        caught_player = move_turrets(game_map)
    if caught_player:
        return True

    return caught_player


def move_guards(game_map: list) -> bool: #move all guards randomly or attack the player
    guards: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" G ")

    for guard_number in range(len(guards)):
        x: int = guards[guard_number][0]
        y: int = guards[guard_number][1]

        #check if an enemy sees the player
        if game_map[y][x-1] == " P " or game_map[y][x+1] == " P " or game_map[y-1][x] == " P " or game_map[y+1][x] == " P ":
            return True

        #choose a random direction
        directions: list[str] = ["up", "right", "down", "left"]
        direction: str = random.choice(directions)

        new_pos: tuple[int, int] = get_new_pos(x, y, direction)

        #move the enemy if the block is empty
        if check_new_pos(game_map, new_pos) == "empty":
            game_map[y][x] = " . "
            game_map[new_pos[1]][new_pos[0]] = " G "

    return False


def move_dogs(game_map: list) -> bool: #move al dogs towards the player or attack
    dogs: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" D ")
    target_zone_size = 2

    for dog_number in range(len(dogs)):
        x: int = dogs[dog_number][0]
        y: int = dogs[dog_number][1]

        #check if an enemy sees the player
        if game_map[y][x-1] == " P " or game_map[y][x+1] == " P " or game_map[y-1][x] == " P " or game_map[y+1][x] == " P ":
            return True

        #get the target position at a random spot around the player
        player_pos: tuple[int, int] = get_player_position(game_map)
        target_pos_x: int = random.randint(a=player_pos[0] - target_zone_size, b=player_pos[0] + target_zone_size)
        target_pos_y: int = random.randint(a=player_pos[1] - target_zone_size, b=player_pos[1] + target_zone_size)

        #chooses the shortest route
        if abs(x - target_pos_x) >= abs(y - target_pos_y): #checks if the target position is closer horizontaly or verticaly
            if target_pos_x > x: #checks if the target position is right or left
                direction = "right"
            else:
                direction = "left"
        else:
            if target_pos_y > y: #checks if the target position is under or above
                direction = "down"
            else:
                direction = "up"

        new_pos: tuple[int, int] = get_new_pos(x, y, direction)

        #move the enemy if the block is empty
        if check_new_pos(game_map, new_pos) == "empty":
            game_map[y][x] = " . "
            game_map[new_pos[1]][new_pos[0]] = " D "

    return False


def move_turrets(game_map: list[list[str]]) -> bool:

    big_turrets: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" T ")
    small_turrets: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" t ")

    for turret_number in range(len(big_turrets)):
        x: int = big_turrets[turret_number][0]
        y: int = big_turrets[turret_number][1]

        #check if an enemy sees the player
        if game_map[y][x-1] == " P " or game_map[y][x+1] == " P " or game_map[y-1][x] == " P " or game_map[y+1][x] == " P ":
            return True

        directions: list[str] = ["up", "right", "down", "left"]

        for direction in directions:
            new_pos: tuple[int, int] = get_new_pos(x, y, direction)

            #shoot in each direction if the block is empty
            if check_new_pos(game_map, new_pos) == "empty":
                if direction == "up":
                    game_map[new_pos[1]][new_pos[0]] = " ^ "
                elif direction == "right":
                    game_map[new_pos[1]][new_pos[0]] = " > "
                elif direction == "down":
                    game_map[new_pos[1]][new_pos[0]] = " v "
                elif direction == "left":
                    game_map[new_pos[1]][new_pos[0]] = " < "

    for turret_number in range(len(small_turrets)):
        x = small_turrets[turret_number][0]
        y = small_turrets[turret_number][1]

        #check if an enemy sees the player
        if game_map[y][x-1] == " P " or game_map[y][x+1] == " P " or game_map[y-1][x] == " P " or game_map[y+1][x] == " P ":
            return True

        directions = ["up", "right", "down", "left"]
        direction: str = random.choice(directions)

        new_pos = get_new_pos(x, y, direction)

        #shoot in each direction if the block is empty
        if check_new_pos(game_map, new_pos) == "empty":
            if direction == "up":
                game_map[new_pos[1]][new_pos[0]] = " ^ "
            elif direction == "right":
                game_map[new_pos[1]][new_pos[0]] = " > "
            elif direction == "down":
                game_map[new_pos[1]][new_pos[0]] = " v "
            elif direction == "left":
                game_map[new_pos[1]][new_pos[0]] = " < "

    return False


def move_projectiles(game_map: list[list[str]]) -> bool:

    up_projectiles: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" ^ ")
    right_projectiles: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" > ")
    down_projectiles: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" v ")
    left_projectiles: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" < ")

    for up_projectile_number in range(len(up_projectiles)):
        x: int = up_projectiles[up_projectile_number][0]
        y: int = up_projectiles[up_projectile_number][1]

        new_pos: tuple[int, int] = get_new_pos(x, y, "up")

        if check_new_pos(game_map, new_pos) == "empty":
            game_map[y][x] = " . "
            game_map[new_pos[1]][new_pos[0]] = " ^ "
        #check if a projectile hits the player
        elif check_new_pos(game_map, new_pos) == "player":
            return True
        else:
            game_map[y][x] = " . "

    for right_projectile_number in range(len(right_projectiles)):
        x = right_projectiles[right_projectile_number][0]
        y = right_projectiles[right_projectile_number][1]

        new_pos = get_new_pos(x, y, "right")

        if check_new_pos(game_map, new_pos) == "empty":
            game_map[y][x] = " . "
            game_map[new_pos[1]][new_pos[0]] = " > "
        #check if a projectile hits the player
        elif check_new_pos(game_map, new_pos) == "player":
            return True
        else:
            game_map[y][x] = " . "

    for down_projectile_number in range(len(down_projectiles)):
        x = down_projectiles[down_projectile_number][0]
        y = down_projectiles[down_projectile_number][1]

        new_pos = get_new_pos(x, y, "down")

        if check_new_pos(game_map, new_pos) == "empty":
            game_map[y][x] = " . "
            game_map[new_pos[1]][new_pos[0]] = " v "
        #check if a projectile hits the player
        elif check_new_pos(game_map, new_pos) == "player":
            return True
        else:
            game_map[y][x] = " . "

    for left_projectile_number in range(len(left_projectiles)):
        x = left_projectiles[left_projectile_number][0]
        y = left_projectiles[left_projectile_number][1]

        new_pos = get_new_pos(x, y, "left")

        if check_new_pos(game_map, new_pos) == "empty":
            game_map[y][x] = " . "
            game_map[new_pos[1]][new_pos[0]] = " < "
        #check if a projectile hits the player
        elif check_new_pos(game_map, new_pos) == "player":
            return True
        else:
            game_map[y][x] = " . "

    return False


def refresh(stdscr, game_map, status) -> None: #refresh the screen with the current map
    stdscr.clear()

    #display the top border
    width: int = len(game_map[0])
    stdscr.addstr(0, 0, " # " * width)

    #get all ennemy types
    enemies: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" G ") #only counts guards, to be changed
    enemies += get_enemy_positions(game_map, ennemy_type=" D ")
    enemies += get_enemy_positions(game_map, ennemy_type=" T ")
    enemies += get_enemy_positions(game_map, ennemy_type=" t ")

    #get all projectiles
    projectiles: list[tuple[int, int]] = get_enemy_positions(game_map, ennemy_type=" ^ ")
    projectiles += get_enemy_positions(game_map, ennemy_type=" > ")
    projectiles += get_enemy_positions(game_map, ennemy_type=" v ")
    projectiles += get_enemy_positions(game_map, ennemy_type=" < ")

    #display the statistics
    stats: str = " # Level: " + str(int(np.ceil(current_level / 2))) #odd and even levels go by pairs (lvl 1 and lvl 2 count as one level)

    if enemies != [] and current_level % 2 == 0: #only show if ennemies are present and the level is an even number (not a text level)
        stats += " | Enemies: " + str(len(enemies))

    if projectiles != [] and current_level % 2 == 0: #only show if projectiles are present on the map and the level is an even number (not a text level)
        stats += " | Projectiles: " + str(len(projectiles))

    if status != "": #only show if there is a specific status to show
        stats += " | " + status

    stdscr.addstr(1, 0, stats)

    #display the map
    for y in range(len(game_map)):
        for x in range(len(game_map[y])):
            tile = game_map[y][x]
            color = enemy_colors.get(tile, 0) if current_level % 2 == 0 else 0
            stdscr.addstr(y + 2, x * 3, tile, color)

    stdscr.refresh()


def game(stdscr) -> None:
    global game_map
    global current_level
    global frames_before_next_shot

    player_pos: tuple[int, int] = get_player_position(game_map)

    stdscr.keypad(True)
    stdscr.timeout(100)

    global enemy_colors
    enemy_colors = init_enemy_colors()

    try:
        game_map = load_last_save()
    except FileNotFoundError:
        save(game_map)

    main_menu = menus.main_menu(stdscr)

    no_save = False
    status: str = ""
    refresh(stdscr, game_map, status)

    while True:

        if main_menu == "Continue":
            no_save = False
            game_map = load_last_save()
            main_menu = "" # reset variable main_menu so if statement doesn't triger again
            for level in levels.levels:
                if levels.levels[level] == game_map:
                    current_level = level # find what level was loaded
            status = ""
            refresh(stdscr, game_map, status)

        elif main_menu == "New game":
            no_save = False
            current_level = 1
            game_map = deepcopy(levels.levels[current_level])
            save(game_map)
            main_menu = "" # reset variable main_menu so if statement doesn't triger again
            status = ""
            refresh(stdscr, game_map, status)

        elif main_menu == "Choose Level":
            current_level = menus.level_chooser(stdscr, levels.levels) * 2 - 1 #level_chooser() only shows half the levels (odd numbered levels) so we multilply the chosen level by 2 to get the actual level and do -1 to get the text level
            game_map = deepcopy(levels.levels[current_level])
            no_save: bool = True
            main_menu = ""
            status = ""
            refresh(stdscr, game_map, status)

        elif main_menu == "Controls":
            menus.controls(stdscr)
            main_menu = menus.main_menu(stdscr)
            status = ""
            refresh(stdscr, game_map, status)

        elif main_menu == "Quit":
            break

        curses.flushinp()
        if main_menu == "":
            key = stdscr.getch()
        else:
            key = None

        if key == 27: #key code for escape
            main_menu = menus.main_menu(stdscr)

        direction = None

        if key in [curses.KEY_UP, ord("z")]:
            direction = "up"
        elif key in [curses.KEY_RIGHT, ord("d")]:
            direction = "right"
        elif key in [curses.KEY_DOWN, ord("s")]:
            direction = "down"
        elif key in [curses.KEY_LEFT, ord("q")]:
            direction = "left"


        if direction and current_level % 2 != 0 or key == 10 and current_level % 2 != 0:
            if no_save == False:
                save(game_map)
            time.sleep(0.2)
            frames_before_next_shot = frames_between_shots
            current_level += 1
            game_map = deepcopy(levels.levels[current_level])
            refresh(stdscr, game_map, status)


        elif direction and current_level % 2 == 0:
            if frames_before_next_shot == 0:
                frames_before_next_shot = frames_between_shots
            else:
                frames_before_next_shot -= 1

            #move the player
            player_pos = get_player_position(game_map)

            player_pos_x: int = player_pos[0]
            player_pos_y: int = player_pos[1]

            new_pos: tuple[int, int] = get_new_pos(player_pos_x, player_pos_y, direction)
            tile: str = check_new_pos(game_map, new_pos)

            if tile == "empty":
                game_map[player_pos_y][player_pos_x] = " . "
                game_map[new_pos[1]][new_pos[0]] = " P "
                status = ""

            elif tile == "ennemy":
                status = "Caught !"
                refresh(stdscr, game_map, status)
                time.sleep(1)

                frames_before_next_shot = frames_between_shots
                game_map = load_last_save()
                current_level -= 1

            elif tile == "portal":
                game_map[player_pos_y][player_pos_x] = " . " #tile where player was becomes empty
                game_map[new_pos[1]][new_pos[0]] = " . " #tile where portal was becomes empty
                new_pos = get_portal_position(game_map)
                game_map[new_pos[1]][new_pos[0]] = " P " #tile where other side of portal was becomes player
                status = ""

            elif tile == "win":
                frames_before_next_shot = frames_between_shots
                status = "Getting closer ..."
                refresh(stdscr, game_map, status)
                time.sleep(0.5)

                if no_save:
                    main_menu = menus.main_menu(stdscr)
                    continue

                current_level += 1
                if current_level > len(levels.levels):
                    main_menu = menus.main_menu(stdscr)
                    continue

                game_map = deepcopy(levels.levels[current_level])
                status = ""
                if no_save == False:
                    save(game_map)

                refresh(stdscr, game_map, status)
                time.sleep(0.5)

                key = None
                direction = None
                continue

            refresh(stdscr, game_map, status)
            time.sleep(0) #time between player refresh and ennemy refresh

            #move enemies after the player moves
            attacked: bool = move_enemies(game_map)

            if attacked:
                status = "Caught !"
                refresh(stdscr, game_map, status)
                time.sleep(1)

                game_map = load_last_save()
                current_level -= 1
                frames_before_next_shot = frames_between_shots

            refresh(stdscr, game_map, status)
            time.sleep(0) #The minimum time before player can act again (in seconds)


curses.wrapper(game)
