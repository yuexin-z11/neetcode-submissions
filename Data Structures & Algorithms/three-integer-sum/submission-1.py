class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []

        # sort the array then 2 pointers 
        # so then it is 2 sum

        nums.sort()
        final = []

        for n in range(len(nums) - 2):
            # compare with previous element
            if n > 0 and nums[n] == nums[n - 1]:
                continue

            left = n + 1
            right = len(nums) - 1
            target = 0 - nums[n]

            while left < right:
                result = nums[left] + nums[right]

                if result > target:
                    right -= 1
                elif result < target:
                    left += 1
                else:
                    final.append([nums[n], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # skip duplicate right values
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return final


