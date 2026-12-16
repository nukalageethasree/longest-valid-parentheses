class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]  # base index to calculate lengths
        longest = 0

        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)  # new base for the next valid substring
                else:
                    longest = max(longest, i - stack[-1])

        return longest


if __name__ == "__main__":
    sol = Solution()
    print(sol.longestValidParentheses("(()"))      # 2
    print(sol.longestValidParentheses(")()())"))   # 4
    print(sol.longestValidParentheses(""))         # 0