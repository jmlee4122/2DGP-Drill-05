from pico2d import *

open_canvas()
background = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

x = 400
y = 300
dir_x = 0
dir_y = 0
is_running = False
is_exit = False
is_dir_right = True
frame = 0

def handle_events():
    global dir_x, dir_y, is_running, is_exit, is_dir_right
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            is_exit = True
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir_x += 1
                is_dir_right = True
                is_running = True
            elif event.key == SDLK_LEFT:
                dir_x -= 1
                is_dir_right = False
                is_running = True
            elif event.key == SDLK_UP:
                dir_y += 1
                is_running = True
            elif event.key == SDLK_DOWN:
                dir_y -= 1
                is_running = True
            elif event.key == SDLK_ESCAPE:
                is_exit = True

        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir_x -= 1
            elif event.key == SDLK_LEFT:
                dir_x += 1
            elif event.key == SDLK_UP:
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                dir_y += 1

        if dir_x == 0 and dir_y == 0:
            is_running = False


def move_direction():
    global is_dir_right
    if is_dir_right:
        character.clip_draw(frame * 100, 100, 100, 100, x, y)
    else:
        character.clip_draw(frame * 100, 0, 100, 100, x, y)

def idle_direction():
    global is_dir_right
    if is_dir_right:
        character.clip_draw(0, 300, 100, 100, x, y)
    else:
        character.clip_draw(0, 200, 100, 100, x, y)
    pass

while True:
    background.draw(400, 300)
    if is_running:
        move_direction()
    else:
        frame = 0
        idle_direction()
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    if 0 <= x <= 800 and 0 <= y <= 600:
        x += dir_x * 5
        y += dir_y * 5
    else:
        if x < 0:
            x = 0
        elif x > 800:
            x = 800
        if y < 0:
            y = 0
        elif y > 600:
            y = 600
    delay(0.05)
    if is_exit:
        break
    pass

close_canvas()