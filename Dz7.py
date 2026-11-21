class PowerOfTwo:
    def __init__(self, max_power):
        self.max_power = max_power
        self.current_power = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current_power > self.max_power:
            raise StopIteration

        result = 2 ** self.current_power
        self.current_power += 1
        return result


powers = PowerOfTwo(5)

for number in powers:
    print(number)