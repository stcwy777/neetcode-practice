class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        main = nums[0]
        freq = 1
        N = len(nums)

        for num in nums[1:]:
            if freq > N // 2:
                return main
            
            if num == main:
                freq += 1
            else:
                freq -= 1
                if freq < 0:
                    main = num
                    freq = 1
        return main