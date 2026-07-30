from controls import Control
from tv import Tv

class ChannelUp(Control):
    def __init__(self, tv: Tv, channel: int):
        self.tv = tv
        self.channel = channel

    def execute(self):
        self.tv.channel_change_up(self.channel)