from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.computer import (
    Computer,
)
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.diskDrive import (
    DiskDrive,
)
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.keyboard import (
    Keyboard,
)
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.mouse import Mouse
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.screen import Screen
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.tower import Tower


if __name__ == "__main__":
    tower = Tower("red", "samsung", "GL500", "50x50")
    screen = Screen("blue", "Samsung", "XP50", "17in")
    mouse = Mouse("black", "Samsung", "L-400")
    keyboard = Keyboard("white", "Samsung", "WT-540")
    disk_drive = DiskDrive("WTV-500", "Samsung")

    computer = Computer(keyboard, mouse, screen, tower, None)

    computer.turn_on()

    computer.screen.turn_on()

    print(f"The model of the mouse is: {computer.mouse.model}")

    computer.start_program("Office")

    print(f"The computer disk drive is: {computer.disk_drive}")
