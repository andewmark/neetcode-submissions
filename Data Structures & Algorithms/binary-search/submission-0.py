class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.binarySearch(0, len(nums)-1, nums, target)

    def binarySearch(self, l, r, nums, target) -> int:
        if l > r:
            return -1
        mid = (l + r) // 2
        print(f"Current Mid: {nums[mid]}")
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            return self.binarySearch(mid+1, r, nums, target)
        return self.binarySearch(l, mid-1, nums, target)
    
        