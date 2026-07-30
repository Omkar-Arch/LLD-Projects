from tv import Tv
from remote import Remote

from power_on import PowerOn
from power_off import PowerOff
from volume_up import VolumeUp
from volume_down import VolumeDown
from channel_up import ChannelUp
from channel_down import ChannelDown


tv = Tv()
remote = Remote()

print("\n========== POWER ON ==========")
remote.take_control(PowerOn(tv))

print("\n========== VOLUME UP ==========")
remote.take_control(VolumeUp(tv, 5))

print("\n========== CHANNEL UP ==========")
remote.take_control(ChannelUp(tv, 2))

print("\n========== VOLUME DOWN ==========")
remote.take_control(VolumeDown(tv, 3))

print("\n========== CHANNEL DOWN ==========")
remote.take_control(ChannelDown(tv, 1))

print("\n========== POWER OFF ==========")
remote.take_control(PowerOff(tv))