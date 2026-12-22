class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closers = {'}': '{', ']': '[', ')': '('}
        # fail when still items in stack at the end of for loop
        # fail when closer dont match with stack[-1]
        # fail when empty stack and closer

        #when do i know that i can append a opening bracket into 
        for i in s:
            if i in closers:
                if stack and stack[-1] == closers[i]:
                    stack.pop()  
                else:
                    return False
            else:
                stack.append(i)          
        if stack:
            return False

        return True   
        