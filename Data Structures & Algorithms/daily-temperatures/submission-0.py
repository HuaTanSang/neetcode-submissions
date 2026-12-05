class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        st = []
        result = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while st and temp > temperatures[st[-1]]:
                idx = st.pop() 
                result[idx] = i - idx
            st.append(i) 
        return result