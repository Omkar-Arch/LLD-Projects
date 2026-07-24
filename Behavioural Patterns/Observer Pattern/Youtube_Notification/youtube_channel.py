from subscribers import Subscriber
from typing import List


class YoutubeChannel:
    def __init__(self, name: str):
        self.name = name
        self.__subscribers: List[Subscriber] = []

    def subscribe(self, subscriber: Subscriber):
        if subscriber not in self.__subscribers:
            self.__subscribers.append(subscriber) 

    def unsubscribe(self, unsubscriber: Subscriber):
        if unsubscriber in self.__subscribers:
            self.__subscribers.remove(unsubscriber)

    def upload_video(self, video_title: str):
        print(f'{self.name} has uploaded a new video: {video_title}')
        self.__notify_subscribers(video_title)

    def __notify_subscribers(self, video_title: str):
        for subscriber in self.__subscribers:
            subscriber.update(video_title)    
        