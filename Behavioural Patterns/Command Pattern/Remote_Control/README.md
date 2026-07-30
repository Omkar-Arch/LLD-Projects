# TV Remote Control using Command Design Pattern

## 📖 Overview

This project demonstrates the **Command Design Pattern** by implementing a simple TV Remote Control system. Instead of the remote directly interacting with the TV, every button press is encapsulated as a separate command object.

The **Remote** acts as the **Invoker**, the **TV** acts as the **Receiver**, and each remote button (Power On, Power Off, Volume Up, Volume Down, Channel Up, Channel Down) is implemented as a separate **Concrete Command**.

This project is part of my **LLD-Projects** repository, where I implement **Gang of Four (GoF) Design Patterns** through practical Python projects.

---

## 🎯 Problem Statement

Design a TV Remote Control system that:

- Encapsulates every button press as a command object.
- Decouples the Remote from the TV implementation.
- Supports different TV operations through interchangeable commands.
- Demonstrates loose coupling between the Invoker and Receiver.
- Follows the Open/Closed Principle by allowing new commands without modifying existing code.

---

## 🏗️ Design Pattern Used

**Command Design Pattern (Behavioral)**

The Command Pattern encapsulates a request as an object, allowing requests to be parameterized, queued, logged, or undone while keeping the Invoker independent of the Receiver.

---

## 👥 GoF Roles

| Role | Class |
|------|-------|
| Invoker | `Remote` |
| Command | `Control` |
| Concrete Command | `PowerOn` |
| Concrete Command | `PowerOff` |
| Concrete Command | `VolumeUp` |
| Concrete Command | `VolumeDown` |
| Concrete Command | `ChannelUp` |
| Concrete Command | `ChannelDown` |
| Receiver | `Tv` |
| Client | `main.py` |

---

## ✨ Features

- Power ON/OFF control
- Increase TV volume
- Decrease TV volume
- Change channel up
- Change channel down
- Command encapsulation
- Loose coupling between Remote and TV
- Easily extensible for new remote buttons

---

## 📂 Project Structure

```text
TV_Remote_Control/

├── controls.py
├── remote.py
├── tv.py
├── power_on.py
├── power_off.py
├── volume_up.py
├── volume_down.py
├── channel_up.py
├── channel_down.py
├── main.py
├── uml_diagram.png
├── output_screenshot.png
├── README.md
└── .gitignore
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd TV_Remote_Control
```

Run the application:

```bash
python main.py
```

---

## 🧪 Sample Output

```text
TV is initialized and is OFF

========== POWER ON ==========
TV is now ON

========== VOLUME UP ==========
TV volume is set to 15

========== CHANNEL UP ==========
TV channel is changed to 3

========== VOLUME DOWN ==========
TV volume is set to 12

========== CHANNEL DOWN ==========
TV channel is changed to 2

========== POWER OFF ==========
TV is now OFF
```

---

## 📈 Future Improvements

- Support multiple remote buttons
- Add Mute command
- Add Favorite Channel command
- Add Undo functionality using Command history
- Support programmable macro commands
- Implement command queue for scheduled actions
- Add Smart TV features (Apps, Settings, Input Source)

---

## 📚 Concepts Practiced

- Command Design Pattern
- Object-Oriented Programming (OOP)
- Abstraction
- Polymorphism
- Composition
- Loose Coupling
- Open/Closed Principle (OCP)
- Gang of Four (GoF) Design Patterns

---

## 📄 License

This project is licensed under the MIT License.