class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        result=[-1]*len(arr)
        rightmax=-1
        for i in range(len(arr)-1,-1,-1):
            current=arr[i]
            result[i]=rightmax
            rightmax=max(current,rightmax)
        return result

            
