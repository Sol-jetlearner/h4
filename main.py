import pgzrun
import random
TITLE="Banana game"
WIDTH=500
HEIGHT=500
banana=Actor("banana")
banana.pos=250,250
message=""
def draw():
    screen.fill("black")
    banana.draw()
    screen.draw.text(message,center=(115,20),color="red",fontsize=30)
def on_mouse_down(pos):
    global message
    if banana.collidepoint(pos):
        banana.x=random.randint(30,470)
        banana.y=random.randint(30,470)
        message="You hit the banana"
    else:
        message="You missed the banana"

pgzrun.go()