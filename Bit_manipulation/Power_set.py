class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        for i in range(2**len(nums)):
            r =[]
            j = 0
            while j < len(nums):
                a = 1 << j

                bit_set = 1 if (a & i) else 0

                if bit_set:
                    r.append(nums[j])
                j+=1
            res.append(r)
        return res
