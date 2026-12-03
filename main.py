from tkinter import *
from classes import *
from Constants import KEY_MOVE_DOWN, KEY_MOVE_LEFT, KEY_MOVE_RIGHT, KEY_MOVE_UP, KEY_TAKE, KEY_RELASE
import menu
def take_chip():
    global taken_chip
    for i in chips:
        if i.intersects(player_hb):
            i.take()
            taken_chip = i
            break
def release():
    global taken_chip
    if taken_chip != None:
        taken_chip.release()
        taken_chip = None
def intersects_borders():
    return not(0 <= px <= width-SIZE and 0 <= py <= height-SIZE)
def move_player(dx, dy):
    global px, py
    canvas.move(player_id, dx, dy)
    player_hb.move(dx, dy)
    px += dx
    py += dy
    if taken_chip != None:
        taken_chip.move(dx, dy)
        for i in chips:
            if taken_chip.intersects(i) and i != taken_chip:
                move_player(-dx, -dy)
                return
    if intersects_borders():
        move_player(-dx, -dy)

def game_controller(event):
    if event.keycode == menu.KEY_ESC:
        menu.change()
    elif event.keycode == KEY_MOVE_DOWN:
        move_player(0, SIZE)
    elif event.keycode == KEY_MOVE_LEFT:
        move_player(-SIZE, 0)
    elif event.keycode == KEY_MOVE_RIGHT:
        move_player(SIZE, 0)
    elif event.keycode == KEY_MOVE_UP:
        move_player(0, -SIZE)
    elif event.keycode == KEY_TAKE:
        take_chip()
    elif event.keycode == KEY_RELASE:
        release()
def key_press(event):
    if menu.mode:
        menu.controller(event)
    else:
        game_controller(event)
window = Tk()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
width = 800
height = 800
x = screen_width // 2 - width // 2
y = screen_height // 2 - height // 2
window.title('15')
window.geometry(f'{width}x{height}+{x}+{y}')
window.resizable(False, False)
canvas = Canvas(window, width=width, height=height, background='white')
chips = []
n = 0
break_time = (width // SIZE) * (height // SIZE) - 1
for y in range(height//SIZE):
    for x in range(width//SIZE):
        chips.append(Chip(canvas, x*SIZE, y*SIZE, n+1))
        n += 1
        if n == break_time:
            break
taken_chip = None
try:
    player_image = PhotoImage(file='Cursor.png')
    player_id = canvas.create_image(100, 100, image=player_image, anchor=NW)
except:
    player_id = canvas.create_oval(100, 100, 110, 110, fill='blue')
player_hb = Hitbox(100, 100, 10, 10)
px = py = 0
menu.create(window, width, height, canvas)
canvas.pack(expand=True, fill=BOTH)
window.bind('<KeyRelease>', key_press)
window.mainloop()