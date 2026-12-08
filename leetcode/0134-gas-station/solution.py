# Runtime: 20 ms
# Memory: 25.8 MB

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n=len(gas)
        if sum(gas) < sum(cost):
            return -1

        diff = 0
        start = 0

        for i in range(n):
            diff+=gas[i]-cost[i]

            if diff<0:
                start=i+1
                diff=0 
        return start
