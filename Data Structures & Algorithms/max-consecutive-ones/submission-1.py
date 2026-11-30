class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count1=0
        maxcount=0
        for num in nums:
            if num==1:
                count1+=1
            else:
                if(maxcount<count1):
                    maxcount=count1
                count1=0
            
        return max(maxcount,count1)