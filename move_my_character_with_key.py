from pico2d import * 

open_canvas()

s_idle = load_image('IDLE.png')
s_run = load_image('RUN.png')
background = load_image('TUK_GROUND.png')

running = False
frame = 0
max_frames = 10 # run 16, idle 10
dir = [0,0]
x,y = 400,400

key_state = {SDLK_a: False, SDLK_d: False, SDLK_w: False, SDLK_s: False}
def handle_events():
    global running, frame, max_frames
    events = get_events()
    for event in events:
        if event.type ==  SDL_KEYDOWN:
            if event.key in key_state:
                key_state[event.key] = True
                running = True
                frame = 0
                max_frames = 16
        elif event.type == SDL_KEYUP:
            if event.key in key_state:
                key_state[event.key] = False
                running = False
                frame = 0
                max_frames = 10

def animation():
    global frame, dir
    frame = (frame +1) % max_frames
    if running:
        if key_state[SDLK_a]:
            s_run.clip_composite_draw(96 * frame, 0, 96, 96,0 ,'h', x, y, 150, 150)
            dir[0] = -1
        if key_state[SDLK_d]:
            s_run.clip_draw(96 * frame, 0, 96, 96, x, y, 150, 150)
            dir[0] = 1
        if key_state[SDLK_w]:
            s_run.clip_draw(96 * frame, 0, 96, 96, x, y, 150, 150)
            dir[1] = 1
        if key_state[SDLK_s]:
            s_run.clip_composite_draw(96 * frame, 0, 96, 96,0 ,'h', x, y, 150, 150)
            dir[1] = -1
    elif not running:
        s_idle.clip_draw(96*frame,0,96,96,x,y,150,150)
        dir = [0,0]

while True:
    background.clip_draw(0,0,1500,1500, 0,0)
    handle_events()
    animation()
    update_canvas()
    x, y = x+dir[0],y+dir[1]

close_cnavas()