class Inventory:
    def __init__(self):
        self._items = []

    def add_item(self, item):
        self._items.append(item)

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

inv = Inventory()
inv.add_item("Notebook")
inv.add_item("Pen")
inv.add_item("Eraser")

print("Count:", len(inv))      # 3
print("Item at 1:", inv[1])    # Pen