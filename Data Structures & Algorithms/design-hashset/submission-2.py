class MyHashSet:

    def __init__(self):
        self._bitmap = bytearray(1000001 // 8 + 1)

    def add(self, key: int) -> None:
        self._bitmap[key >> 3] |= (1 << (key & 7))

    def remove(self, key: int) -> None:
        self._bitmap[key >> 3] &= ~(1 << (key & 7))

    def contains(self, key: int) -> bool:
        return bool(self._bitmap[key >> 3] & (1 << (key & 7)))


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)