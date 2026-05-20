from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.diskDrive import (
    DiskDrive,
)
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.keyboard import (
    Keyboard,
)
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.mouse import Mouse
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.screen import Screen
from manual.src.modules.MF0227_3.UF2404.Clases_Objetos.Project_1.tower import Tower


class Computer:
    disk_drive: DiskDrive
    keyboard: Keyboard
    mouse: Mouse
    screen: Screen
    tower: Tower

    def __init__(self, keyboard, mouse, screen, tower, disk_drive=None):
        self.disk_drive = disk_drive
        self.keyboard = keyboard
        self.mouse = mouse
        self.screen = screen
        self.tower = tower

    def turn_on(self):
        print("You turn in the computer")

    def turn_off(self):
        print("You turn off the computer")

    def start_program(self, program: str):
        print(f"Starting: {program}")
