class Quadrant:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def coordinate_hash(coordinate):
        if coordinate < 3:
            return "top"
        elif coordinate < 6:
            return "middle"
        else:
            return "bottom"
    
    def hash_key(self):
        y = Quadrant.coordinate_hash(self.y)
        x = Quadrant.coordinate_hash(self.x)
        return f"{y}_{x}"

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
    
        return self.hash_key() == other.hash_key()

    def __hash__(self):
        return hash(self.hash_key())

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        quadrants = defaultdict(set)
        columns = defaultdict(set)
        
        for y in range(9):
            row = set()
            for x in range(9):
                num = board[y][x]

                if num == '.':
                    continue

                q = Quadrant(x, y)
                qs = quadrants[num]
                if q in qs:
                    return False
                qs.add(q)

                if num in row:
                    return False
                row.add(num)

                column = columns[x]
                if num in column:
                    return False
                column.add(num)

        return True