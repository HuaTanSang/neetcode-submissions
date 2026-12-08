class TimeMap:

    def __init__(self):
        self.elements: dict[str, list[tuple[str, int]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.elements.setdefault(key, []).append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        items = self.elements.get(key, [])
        left, right = 0, len(items) - 1

        while left <= right:
            mid = (left + right) // 2

            if items[mid][1] <= timestamp:
                left = mid + 1
            else:
                right = mid - 1

        return items[right][0] if right >= 0 else ""