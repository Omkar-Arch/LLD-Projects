from subscribers import Subscriber
from user import User
from youtube_channel import YoutubeChannel



channel = YoutubeChannel("CodeWithHarry")

alice = User("Alice")
bob = User("Bob")
charlie = User("Charlie")

channel.subscribe(alice)
channel.subscribe(bob)
channel.subscribe(charlie)

channel.upload_video("Observer Pattern Explained")

print("----------------")

channel.unsubscribe(bob)

channel.upload_video("Strategy Pattern Explained")