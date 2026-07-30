from controls import Control
from tv import Tv

class PowerOn(Control):
    def __init__(self, tv: Tv):
        self.tv = tv

    def execute(self):
        self.tv.power_on()