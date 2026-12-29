class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        N1, N2 = len(nums1), len(nums2)
        i = j = 0
        m1 = m2 = 0

        for _ in range((N1 + N2) // 2 + 1):
            m2 = m1
            if i < N1 and j < N2:
                if nums1[i] > nums2[j]:
                    m1 = nums2[j]
                    j += 1
                else:
                    m1 = nums1[i]
                    i += 1
            elif i < N1:
                m1 = nums1[i]
                i += 1
            else:
                m1 = nums2[j]
                j += 1
        
        if (N1 + N2) % 2 == 1:
            return float(m1)
        else:
            return (m1 + m2) / 2.0
        