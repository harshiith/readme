#!/usr/bin/env python3
"""Simple terminal Snake game using curses (stdlib only).

Run with: python -m snake_game.terminal_game
or:       python snake_game/terminal_game.py
"""

import curses
import random
from collections import deque

# Game constants
INITIAL_DELAY_MS = 120   # ms per tick; lower = faster
MIN_DELAY_MS = 50        # speed cap
SPEEDUP_EVERY = 5        # foods eaten between speed bumps
SPEEDUP_MS = 8           # ms shaved off per speed bump

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


def main(stdscr):
    curses.curs_set(0)           # hide cursor
    stdscr.nodelay(True)         # non-blocking getch
    stdscr.timeout(INITIAL_DELAY_MS)

    height, width = stdscr.getmaxyx()
    # playable area (leave a border)
    play_h = height - 2
    play_w = width - 2
    if play_h < 5 or play_w < 10:
        raise SystemExit("Terminal too small — resize to at least ~12x32.")

    def place_food(snake):
        while True:
            pos = (random.randint(0, play_w - 1), random.randint(0, play_h - 1))
            if pos not in snake:
                return pos

    def reset():
        mid_x, mid_y = play_w // 2, play_h // 2
        snake = deque([(mid_x, mid_y), (mid_x - 1, mid_y), (mid_x - 2, mid_y)])
        direction = RIGHT
        pending = direction               # next direction (input buffer)
        food = place_food(snake)
        score = 0
        foods_eaten = 0
        delay = INITIAL_DELAY_MS
        return snake, direction, pending, food, score, foods_eaten, delay

    snake, direction, pending, food, score, foods_eaten, delay = reset()

    def draw():
        stdscr.erase()
        # border
        stdscr.border()
        # food
        stdscr.addch(food[1] + 1, food[0] + 1, '*')
        # snake (head 'O', body 'o')
        for i, (x, y) in enumerate(snake):
            ch = 'O' if i == 0 else 'o'
            try:
                stdscr.addch(y + 1, x + 1, ch)
            except curses.error:
                pass
        # status
        stdscr.addstr(0, 2, f" Score: {score} ")
        stdscr.addstr(0, width - 18, f" Len: {len(snake)} ")
        stdscr.refresh()

    def game_over():
        msg = f" GAME OVER — score {score}, press 'q' to quit, 'r' to restart "
        stdscr.nodelay(False)
        stdscr.addstr(height // 2, max(0, (width - len(msg)) // 2), msg)
        stdscr.refresh()
        while True:
            ch = stdscr.getch()
            if ch in (ord('q'), 27):
                return False
            if ch in (ord('r'), ord('R'), ord(' ')):
                return True

    while True:
        # Drain input; last valid direction wins, but reject 180° reversals.
        while True:
            ch = stdscr.getch()
            if ch == -1:
                break
            if ch == curses.KEY_UP and direction != DOWN:
                pending = UP
            elif ch == curses.KEY_DOWN and direction != UP:
                pending = DOWN
            elif ch == curses.KEY_LEFT and direction != RIGHT:
                pending = LEFT
            elif ch == curses.KEY_RIGHT and direction != LEFT:
                pending = RIGHT
            elif ch in (ord('q'), 27):
                return
            elif ch == ord(' '):
                # pause
                stdscr.nodelay(False)
                stdscr.addstr(height // 2, width // 2 - 4, " PAUSED ")
                stdscr.refresh()
                while stdscr.getch() == -1:
                    pass
                stdscr.nodelay(True)
                stdscr.timeout(delay)

        direction = pending
        hx, hy = snake[0]
        dx, dy = direction
        new_head = (hx + dx, hy + dy)

        # collisions
        if (new_head[0] < 0 or new_head[0] >= play_w or
                new_head[1] < 0 or new_head[1] >= play_h):
            if not game_over():
                return
            snake, direction, pending, food, score, foods_eaten, delay = reset()
            stdscr.nodelay(True)
            stdscr.timeout(delay)
            continue
        if new_head in snake:
            if not game_over():
                return
            snake, direction, pending, food, score, foods_eaten, delay = reset()
            stdscr.nodelay(True)
            stdscr.timeout(delay)
            continue

        snake.appendleft(new_head)
        if new_head == food:
            score += 10
            foods_eaten += 1
            if foods_eaten % SPEEDUP_EVERY == 0 and delay > MIN_DELAY_MS:
                delay = max(MIN_DELAY_MS, delay - SPEEDUP_MS)
                stdscr.timeout(delay)
            food = place_food(snake)
        else:
            snake.pop()

        draw()


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        pass
