class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n=len(temperatures)
        res=[0]*n
        stack=[]
        for i in range(n):
            if not stack:
                stack.append(i)
            elif temperatures[i]>temperatures[stack[-1]]:
                while stack and temperatures[stack[-1]]<temperatures[i]:
                    res[stack[-1]]=i-stack[-1]
                    stack.pop()
                stack.append(i)
            else:
                stack.append(i)
        return res



