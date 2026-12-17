"""Python self-check. Complete the TODOs, then run this file:

    python weeks/essential-reading/python_check.py
"""


class Shelf:
    def __init__(self):
        # TODO: create an empty list called self.books
        pass

    def add(self, title, year):
        # TODO: raise ValueError if title is empty
        # TODO: add a dictionary with the keys "title" and "year" to self.books
        pass

    def after(self, year):
        # TODO: return the titles published after `year`, in alphabetical order
        pass


if __name__ == "__main__":
    shelf = Shelf()
    shelf.add("Wings of Fire", 1999)
    shelf.add("A Brief History of Time", 1988)
    shelf.add("Sapiens", 2011)
    assert shelf.after(1990) == ["Sapiens", "Wings of Fire"], "after() is not right yet"
    try:
        shelf.add("", 2020)
    except ValueError:
        print("All correct. You are ready for Week 1.")
    else:
        raise AssertionError("add() should raise ValueError when the title is empty")
