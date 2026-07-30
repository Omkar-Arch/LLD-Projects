from controls import Control

class Remote:
    def take_control(self, control: Control):
        control.execute()