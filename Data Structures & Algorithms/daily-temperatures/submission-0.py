class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0 for _ in range(len(temperatures))]
        stack = []
        for today in range(len(temperatures)):
            while stack and temperatures[today] > temperatures[stack[-1]]:
                day = stack.pop()
                answer[day] = today - day
            stack.append(today)
        return answer

        