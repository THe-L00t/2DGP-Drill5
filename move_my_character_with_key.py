from pico2d import * 

open_canvas()

s_idle = load_image('IDLE.png')
s_run = load_image('RUN.png')

running = False
frame = 0
max_frames = 10
dir = [0,0]

key_state = {SDLK_a: False, SDLK_d: False, SDLK_w: False, SDLK_s: False}
def handle_events():


def animation():


while True:
    handle_events()
    animation()

close_cnavas()