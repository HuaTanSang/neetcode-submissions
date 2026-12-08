class TimeMap:

    def __init__(self):
        self.elements: dict[str, list[str, int]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.elements.setdefault(key, []).append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        if self.elements[key][-1][1] <= timestamp: 
            return self.elements[key][-1][0]
        
        keyname = self.elements[key]
        left = 0
        right = len(keyname) - 1

        while left <= right: 
            mid = (left + right) // 2

            if keyname[mid][-1] == timestamp: 
                return keyname[mid][0]
            elif keyname[mid][-1] > timestamp:
                left = mid + 1 
            else: 
                right = mid - 1
        return self.elements[key][-1][0]