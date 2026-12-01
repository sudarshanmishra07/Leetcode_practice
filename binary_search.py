class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l=0                         #setting lower bound
        u=len(nums)-1               #setting upper bound
        while l <= u:
            mid = (l+u)//2          # mid value
            if nums[mid]==target:   #checking condition
                return mid
            else:
                if nums[mid]<target:    #checking condition
                    l=mid+1             #search in right side
                else:
                    u=mid-1             #search in left side
        return - 1