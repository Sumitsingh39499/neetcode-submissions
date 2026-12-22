class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        min_value=1
        n=len(piles)
        max_value=max(piles)
        while(min_value < max_value):
            mid=min_value + (max_value - min_value)//2
            count=0
            for i in range(n):
                count +=piles[i] // mid
                if(piles[i]%mid != 0):
                    count+=1 
            if(count>h):
                min_value=mid+1
            elif(count<=h):
                max_value=mid
        return min_value