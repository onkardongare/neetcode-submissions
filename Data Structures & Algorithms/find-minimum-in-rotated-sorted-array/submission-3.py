class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) -1
        smallest = nums[0]

        while low <= high:  
            mid = (low + high) // 2

            if nums[mid] < smallest:
                smallest = nums[mid]
            if nums[low] < smallest:
                smallest = nums[low]

            if nums[low] <= nums[mid]:
                low = mid + 1

            else:
                high = mid -1
            
        return smallest