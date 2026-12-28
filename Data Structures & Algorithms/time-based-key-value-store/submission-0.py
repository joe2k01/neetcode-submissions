class TimeMap:

    def __init__(self):
        self.hm = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hm[key].append([value, timestamp])


    def get(self, key: str, timestamp: int) -> str:
        res = ""
        arr = self.hm[key]

        l = 0
        r = len(arr) - 1
        while l <= r:
            m = l + (r - l) // 2
            value, ts = arr[m]

            if ts <= timestamp:
                res = value
                l = m + 1
            else:
                r = m - 1
        
        return res
