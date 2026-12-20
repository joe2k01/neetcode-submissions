class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complementary = defaultdict(list)

        for i, n in enumerate(nums):
            complementary[n].append(i)
        
        for i, n in enumerate(nums):
            c = target - n
            
            j = complementary.get(c)
            if j is not None:
                try:
                    sanitised = next(filter(lambda x: x != i, j))
                    return [i, sanitised]
                except:
                    continue
        
        return []