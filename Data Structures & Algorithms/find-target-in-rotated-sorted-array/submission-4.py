class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid

            if nums[low] <= nums[mid]:       # left half is sorted
                if nums[low] <= target < nums[mid]:
                    high = mid - 1           # target is in left
                else:
                    low = mid + 1            # target is in right
            else:                             # right half is sorted
                if nums[mid] < target <= nums[high]:
                    low = mid + 1            # target is in right
                else:
                    high = mid - 1           # target is in left

        return -1   