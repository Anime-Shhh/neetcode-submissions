class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        cars.sort(key=lambda x: -x[0])

        stack = []

        for i, (pos, speed) in enumerate(cars):
            time = (target-pos)/speed
            if stack and time <= stack[-1]:
                continue
            stack.append(time)
        return len(stack)
