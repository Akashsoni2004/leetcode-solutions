class Solution(object):
    def search(self, nums, target):
        LB = 0
        UB = len(nums) - 1

        while(LB<=UB):
            mid = LB+((UB - LB)//2)
            if target < nums[mid]:
                UB = mid - 1
            elif target > nums[mid]:
                LB = mid+1
            else:
                return mid
        return -1

        