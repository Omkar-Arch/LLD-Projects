from Text_memento import TextMemento
from typing import List


class History:
    def __init__(self):
        self.__history: List[TextMemento] = []
        self.__redo_history: List[TextMemento] = []

    def save_state(self, tm: TextMemento):
        self.__history.append(tm)
        self.__redo_history.clear()

    def undo(self) -> TextMemento:
        if len(self.__history) > 0:
            snapshot = self.__history.pop()
            self.__redo_history.append(snapshot)
            if len(self.__history) == 0:
                return TextMemento("")
            return self.__history[-1]
        else:
            return TextMemento("")

    def redo(self) -> TextMemento:
        if len(self.__redo_history) > 0:
            snapshot = self.__redo_history.pop()
            self.__history.append(snapshot)
            return snapshot
        else:
            return TextMemento("")    


    def get_history(self):
        for i in range(len(self.__history)):
            print(f"{i} = {self.__history[i].get_saved_text()}")

    def get_redo_history(self):
        for i in range(len(self.__redo_history)):
            print(f"{i} = {self.__redo_history[i].get_saved_text()}")        