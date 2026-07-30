from controls import Control
from tv import Tv

class VolumeDown(Control):
    def __init__(self, tv: Tv, volume: int):
        self.tv = tv
        self.volume = volume

    def execute(self):
        self.tv.low_volume(self.volume)