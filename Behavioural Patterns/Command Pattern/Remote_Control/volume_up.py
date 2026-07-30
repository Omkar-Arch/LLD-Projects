from controls import Control
from tv import Tv

class VolumeUp(Control):
    def __init__(self, tv: Tv, volume: int):
        self.tv = tv
        self.volume = volume

    def execute(self):
        self.tv.high_volume(self.volume)