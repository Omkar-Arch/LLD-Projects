# Text Editor using Memento Design Pattern

## 📖 Overview

This project demonstrates the **Memento Design Pattern** by implementing a simple text editor that supports **Undo** and **Redo** operations while preserving encapsulation.

The **TextEditor** acts as the **Originator**, **TextMemento** stores snapshots of the editor's state, and **History** acts as the **Caretaker** by managing undo and redo stacks.

This project is part of my **LLD-Projects** repository, where I implement GoF Design Patterns through practical Python projects.

---

## 🎯 Problem Statement

Design a text editor that:

- Allows users to write text.
- Saves snapshots of the editor's state.
- Supports Undo operations.
- Supports Redo operations.
- Preserves encapsulation by preventing direct access to saved states.

---

## 🏗️ Design Pattern Used

**Memento Design Pattern (Behavioral)**

The Memento Pattern captures and stores an object's internal state so that it can be restored later without exposing its implementation details.

---

## 👥 GoF Roles

| Role | Class |
|------|-------|
| Originator | `TextEditor` |
| Memento | `TextMemento` |
| Caretaker | `History` |
| Client | `main.py` |

---

## ✨ Features

- Write text
- Save editor state
- Undo changes
- Redo changes
- Maintains separate Undo and Redo stacks
- Preserves encapsulation
- Demonstrates state restoration using snapshots

---

## 📂 Project Structure

```
01_Text_Editor/

├── history.py
├── text_editor.py
├── text_memento.py
├── main.py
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
cd 01_Text_Editor
```

Run:

```bash
python main.py
```

---

## 🧪 Sample Output

```
Current Text:
Hello World Good Bye

--------------------

Undo

Hello World

--------------------

Undo



--------------------

Redo

Hello World

--------------------

Redo

Hello World Good Bye
```

---

## 📈 Future Improvements

- Multiple document support
- Persistent history using files
- Snapshot timestamps
- Maximum history size
- Rich text formatting
- Save/Load editor state

---

## 📚 Concepts Practiced

- Object-Oriented Programming
- Encapsulation
- Composition
- Memento Design Pattern
- State Restoration
- Stack-based Undo/Redo
- GoF Design Patterns

---

## 📄 License

This project is licensed under the MIT License.