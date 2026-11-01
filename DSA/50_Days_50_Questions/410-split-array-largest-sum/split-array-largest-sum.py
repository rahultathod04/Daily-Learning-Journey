class Solution(object):
    def splitArray(self, nums, k):
        
        def canSplit(max_sum):
            subarray_count = 1
            current_sum = 0
            
            for num in nums:
                if current_sum + num > max_sum:
                    subarray_count += 1
                    current_sum = num
                    if subarray_count > k:
                        return False
                else:
                    current_sum += num
            return True

        low = max(nums)
        high = sum(nums)
        ans = high
        
        while low <= high:
            mid = (low + high) // 2
            
            if canSplit(mid):
                ans = mid        
                high = mid - 1
            else:
                low = mid + 1   
                
        return ans

        