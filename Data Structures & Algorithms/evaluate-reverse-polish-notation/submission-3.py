class Solution:
    
    def evalRPN(self, tokens: List[str]) -> int:
        import operator
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda a, b: int(a / b)
        }

        st = [] 

        for token in tokens: 
            if token in ops: 
                right = int(st.pop())
                left = int(st.pop()) 
                st.append(ops[token](left, right))
            else:
                st.append(token) 

        return int(st.pop())
            