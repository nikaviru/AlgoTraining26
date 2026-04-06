import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())
            
    s = input().strip()

    dp = [0] * n 

    for i in range(n):
        if s[i] not in 'ah':
            dp[i] = 0
        elif i == 0:
            dp[i] = 1
        else:
            if s[i-1] in 'ah' and s[i] != s[i-1]:
                dp[i] = dp[i-1] + 1
            else:
                dp[i] = 1
    print(max(dp))

    # print(data)
    
if __name__ == '__main__':
    main()
