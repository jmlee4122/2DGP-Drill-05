from pico2d import *

open_canvas()
background = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

x = 400
y = 300
dir_x = 0
dir_y = 0

while True:
    background.draw(400, 300)
    character.clip_draw(frame * 100, 100, 100, 100, x, y)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    x += dir_x * 5
    y += dir_y * 5
    delay(0.05)
    pass

close_canvas()