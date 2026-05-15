from diskDrive import DiskDrive
from keyboard import Keyboard
from mouse import Mouse
from screen import Screen
from tower import Tower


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
