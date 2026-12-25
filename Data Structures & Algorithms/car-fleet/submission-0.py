class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_positions = sorted(map(
            lambda x: (x[1], speed[x[0]]),
            enumerate(position)
        ), key=lambda x: x[0], reverse=True)

        fleets = []

        for pos, spe in sorted_positions:
            time = (target - pos) / spe

            if not (fleets and time <= fleets[-1]):
                fleets.append(time)
        
        return len(fleets)