from screen.menu import Menu
from screen.level import Level
from core.config import WIDTH, HEIGHT, STATE_MENU, STATE_LEVEL

state = STATE_MENU

menu, level = Menu(), Level()

def draw():

    if state == STATE_MENU:
        menu.draw()
    else:
        level.draw()

def update():
    
    if state == STATE_MENU:
        menu.update()
    else:
        level.update()

