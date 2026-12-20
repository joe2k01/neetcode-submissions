class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)

        ordered = sorted(c.items(), key=lambda x: -x[1])

        return list(
            map(lambda x: x[0], ordered[:k])
        )