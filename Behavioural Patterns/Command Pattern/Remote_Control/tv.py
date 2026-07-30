class Tv:
    def __init__(self):
        self.is_on = False
        self.__volume = 10
        self.__channel = 1
        print("TV is initialized and is OFF")  
    
    def power_on(self):
        self.is_on = True
        print("TV is now ON")

    def power_off(self):
        self.is_on = False
        print("TV is now OFF")

    def high_volume(self, volume: int):
        self.__volume += volume
        if self.is_on:
            print(f"TV volume is set to {self.__volume}")
        else:
            print("TV is OFF. Cannot change volume.")

    def low_volume(self, volume: int):
            self.__volume -= volume
            if self.is_on:
                print(f"TV volume is set to {self.__volume}")
            else:
                print("TV is OFF. Cannot change volume.")

    def channel_change_up(self, channel_no: int):
        self.__channel += channel_no
        if self.is_on:
            print(f"TV channel is changed to {self.__channel}")
        else:
            print("TV is OFF. Cannot change channel.")

    def channel_change_down(self, channel_no: int):
            self.__channel -= channel_no
            if self.is_on:
                print(f"TV channel is changed to {self.__channel}")
            else:
                print("TV is OFF. Cannot change channel.")        