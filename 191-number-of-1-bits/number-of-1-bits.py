class Solution:
    def hammingWeight(self, n: int) -> int:
        cnt=0
        while n!=0:
            res=n%2
            if res & 1==1:
                cnt+=1
            n=n//2
        return cnt

        

        