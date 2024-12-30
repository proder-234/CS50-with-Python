class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("Capacity must be non-negative")
        self.capacity = capacity
        self.size = 0

    def __str__(self):
        return "🍪" * self.size

    def deposit(self, n):
        if n < 0:
            raise ValueError("Cannot deposit a negative number of cookies")
        new_size = self.size + n
        if new_size > self.capacity:
            raise ValueError(f"Cannot deposit more than {self.capacity} cookies")
        self.size = new_size

    def withdraw(self, n):
        if n < 0:
            raise ValueError("Cannot withdraw a negative number of cookies")
        new_size = self.size - n
        if new_size < 0:
            raise ValueError("Not enough cookies to withdraw")
        self.size = new_size

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if value < 0:
            raise ValueError("Capacity must be non-negative")
        self._capacity = value

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value < 0:
            raise ValueError("Size cannot be negative")
        if value > self._capacity:
            raise ValueError("Size cannot exceed capacity")
        self._size = value
