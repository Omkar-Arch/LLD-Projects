from subscribers import Subscriber

class User(Subscriber):

    def __init__(self, name: str):
        self.name = name

    def update(self, video_title: str):
        print(f"{self.name} received notification: {video_title}")