class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)-1):
            maxnum=max(arr[i+1:len(arr)])
            arr[i]=maxnum

        arr[-1]= -1

        return arr
