from re import error


class TimeMap:
    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        left = 0
        right = len(self.store[key]) - 1

        val_at_largest = ""
        while left <= right:
            mid = (left + right) // 2
            curr_time = self.store[key][mid][0]
            if curr_time == timestamp:
                val_at_largest = self.store[key][mid][1]
                break
            elif curr_time < timestamp:
                left = mid + 1
                val_at_largest = self.store[key][mid][1]
            else:
                right = mid - 1
        return val_at_largest
