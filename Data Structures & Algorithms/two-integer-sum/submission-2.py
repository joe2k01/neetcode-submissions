class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complementary = defaultdict(list)

        for i, n in enumerate(nums):
            complementary[n].append(i)
        
        for i, n in enumerate(nums):
            c = target - n
            
            j_list = complementary.get(c, [])
            
            for j in j_list:
                if j != i:
                    return [i, j]
            
        return []