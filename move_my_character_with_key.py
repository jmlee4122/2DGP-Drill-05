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
frame = 0

def handle_events():
    global dir_x, dir_y, is_running, is_exit
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            is_exit = True
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir_x += 1
                is_running = True
            elif event.key == SDLK_LEFT:
                dir_x -= 1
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




while True:
    background.draw(400, 300)
    character.clip_draw(frame * 100, 100, 100, 100, x, y)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    x += dir_x * 5
    y += dir_y * 5
    delay(0.05)

    if is_exit:
        break
    pass

close_canvas()