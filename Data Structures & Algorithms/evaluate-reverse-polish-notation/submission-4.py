class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        """
        Note to take:
         . push the values untill its digit
         . after encountering the operator pop 2 operands and push back the result
         . if not enough operand skip it 
        """

        stack=[]

        for token in tokens:
            if token =="+" and len(stack)>=2 :
                right=stack.pop()
                left=stack.pop()
                stack.append(left+right)
            elif token=="-" and len(stack)>=2 :
                right=stack.pop()
                left=stack.pop()
                stack.append(left-right)
            elif token=="*" and len(stack)>=2 :
                right=stack.pop()
                left=stack.pop()
                stack.append(left*right)
            elif token=="/" and len(stack)>=2 :
                right=stack.pop()
                left=stack.pop()
                stack.append(int(left/right))
            else:
                stack.append(int(token))
        
        return stack[-1]
            
