class Counter:
    total_count = 0

    def __init__(self):
        Counter.total_count += 1

    @classmethod
    def get_count(cls):
        return cls.total_count

# Create 5 objects
c1 = Counter()
c2 = Counter()
c3 = Counter()
c4 = Counter()
c5 = Counter()

print("Total objects created:", Counter.get_count())  # 5