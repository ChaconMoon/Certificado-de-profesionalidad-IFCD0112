from computer import Computer
from diskDrive import DiskDrive
from keyboard import Keyboard
from mouse import Mouse
from screen import Screen
from tower import Tower


if __name__ == "__main__":
    tower = Tower("red", "samsung", "GL500", "50x50")
    screen = Screen("blue", "Samsung", "XP50", "17in")
    mouse = Mouse("black", "Samsung", "L-400")
    keyboard = Keyboard("white", "Samsung", "WT-540")
    disk_drive = DiskDrive("WTV-500", "Samsung")

    computer = Computer(keyboard, mouse, screen, tower, None)

    computer.turn_in()

    computer.screen.turn_in()

    print(f"The model of the mouse is: {computer.mouse.model}")

    computer.start_program("Office")

    print(f"The computer disk drive is: {computer.disk_drive}")
