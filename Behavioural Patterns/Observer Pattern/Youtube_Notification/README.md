# YouTube Notification System using Observer Design Pattern

## 📖 Overview

This project demonstrates the **Observer Design Pattern** by implementing a simple YouTube notification system.

A **YouTube Channel** acts as the **Subject**, while multiple **Subscribers** act as **Observers**. Whenever the channel uploads a new video, all subscribed users are automatically notified.

This project is part of my **LLD-Projects** repository, where I am implementing GoF Design Patterns through practical Python projects.

---

## 🎯 Problem Statement

Design a notification system where:

- Users can subscribe to a YouTube channel.
- Users can unsubscribe at any time.
- Whenever a new video is uploaded, every subscriber receives a notification automatically.
- The channel should not need to know the implementation details of individual subscribers.

---

## 🏗️ Design Pattern Used

**Observer Design Pattern (Behavioral)**

The Observer Pattern defines a **one-to-many dependency** between objects so that when one object changes its state, all dependent objects are notified automatically.

---

## 👥 GoF Roles

| Role | Class |
|------|-------|
| Subject | `YoutubeChannel` |
| Observer | `Subscriber` (Abstract Class) |
| Concrete Observer | `User` |
| Client | `main.py` |

---

## ✨ Features

- Subscribe to a channel
- Unsubscribe from a channel
- Upload new videos
- Automatic notification to all subscribers
- Uses abstraction through Python's `ABC` module
- Demonstrates loose coupling between Subject and Observers

---

## 📂 Project Structure

```
01_YouTube_Notification/

├── subscriber.py
├── youtube_channel.py
├── user.py
├── main.py
├── README.md
├── uml_diagram.png
└── screenshots/
    └── output.png
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd 01_YouTube_Notification
```

Run:

```bash
python main.py
```

---

## 🧪 Sample Output

```
CodeWithHarry has uploaded a new video:
Observer Pattern Explained

Alice received notification: Observer Pattern Explained
Bob received notification: Observer Pattern Explained
Charlie received notification: Observer Pattern Explained

-----------------------------------

Bob unsubscribed.

-----------------------------------

CodeWithHarry has uploaded a new video:
Strategy Pattern Explained

Alice received notification: Strategy Pattern Explained
Charlie received notification: Strategy Pattern Explained
```

---

## 📈 Future Improvements

- Notification Preferences
- Email Notifications
- Push Notifications
- Multiple YouTube Channels
- Subscriber Notification History
- Notification Priority

---

## 📚 Concepts Practiced

- Object-Oriented Programming
- Abstraction
- Interfaces using Abstract Base Classes
- Observer Design Pattern
- Loose Coupling
- One-to-Many Relationships

---

## 📄 License

This project is licensed under the MIT License.