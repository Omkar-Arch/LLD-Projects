from History import History
from Text_editor import TextEditor
from Text_memento import TextMemento

text_editor = TextEditor()
history = History()

# Initial text
text_editor.write("Hello")
text_editor.write(" World")
history.save_state(text_editor.save())

text_editor.write(" Nice To Meet You")
text_editor.write(" Have a Good Day !!")
history.save_state(text_editor.save())

print("Current :", text_editor.get_text())
print("----------------------")

# Undo 1
text_editor.restore(history.undo())
print("Undo 1  :", text_editor.get_text())

# Undo 2
text_editor.restore(history.undo())
print("Undo 2  :", text_editor.get_text())

print("----------------------")

# Redo 1
text_editor.restore(history.redo())
print("Redo 1  :", text_editor.get_text())

# Redo 2
text_editor.restore(history.redo())
print("Redo 2  :", text_editor.get_text())

print("----------------------")

print("History")
history.get_history()

print("----------------------")

print("Redo History")
history.get_redo_history()

