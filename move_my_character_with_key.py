from pico2d import * 

open_canvas(1000,1000)

s_idle = load_image('IDLE.png')
s_run = load_image('RUN.png')
background = load_image('TUK_GROUND.png')

running = True
move = False
frame = 0
max_frames = 10 # run 16, idle 10
dir = [0,0]
x,y = 400,400

key_state = {SDLK_a: False, SDLK_d: False, SDLK_w: False, SDLK_s: False,
             SDLK_LEFT: False, SDLK_RIGHT: False, SDLK_UP: False, SDLK_DOWN: False}
def handle_events():
    global running, frame, max_frames, move
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False
        if event.type ==  SDL_KEYDOWN:
            if event.key in key_state:
                key_state[event.key] = True
                move = True
                frame = 0
                max_frames = 16
        elif event.type == SDL_KEYUP:
            if event.key in key_state:
                key_state[event.key] = False
                move = False
                frame = 0
                max_frames = 10

def animation():
    global frame, dir
    frame = (frame +1) % max_frames
    if move:
        if key_state[SDLK_a] or key_state[SDLK_LEFT]:
            dir[0] = -1
        if key_state[SDLK_d] or key_state[SDLK_RIGHT]:
            dir[0] = 1
        if key_state[SDLK_w] or key_state[SDLK_UP]:
            dir[1] = 1
        if key_state[SDLK_s] or key_state[SDLK_DOWN]:
            dir[1] = -1
        if dir[0] > 0 or (dir[1] != 0 and dir[0] == 0):
            s_run.clip_draw(96 * frame, 0, 96, 96, x, y, 150, 150)
        elif dir[0] < 0 :
            s_run.clip_composite_draw(96 * frame, 0, 96, 96, 0, 'h', x, y, 150, 150)


    elif not move:
        s_idle.clip_draw(96*frame,0,96,96,x,y,150,150)
        dir = [0,0]

while running:
    background.draw(500,500,1280,1024)
    handle_events()
    animation()
    update_canvas()
    x, y = x+dir[0]*3,y+dir[1]*3
    if(x <0 or x>1000):
        x = x - dir[0]*3
    if(y <0 or y>1000):
        y = y - dir[1]*3
    delay(0.016)

close_canvas()