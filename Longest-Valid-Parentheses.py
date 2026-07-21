def longestValidParentheses(s):
    n = len(s)
    longest = 0

    for i in range(n):
        open_count = 0
        close_count = 0

        for j in range(i, n):
            if s[j] == '(':
                open_count += 1
            else:
                close_count += 1

            if close_count > open_count:
                break

            if open_count == close_count:
                length = j - i + 1
                if length > longest:
                    longest = length

    return longest


s = input()
print(longestValidParentheses(s))