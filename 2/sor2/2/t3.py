import sys




def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    s = input().strip()
    n = len(s)

    max_cnt = max(s.count(c) for c in set(s))


    ans = 1

    for c in set(s):
        
        if s.count(c) != max_cnt: continue
        p = [i for i in range(len(s)) if s[i]==c]

        cur = 1
        while all(i + cur < n and s[i+cur]==s[p[0] + cur]  for i in p):
            cur+=1

        ans = max(ans, cur)

    print(ans)

if __name__ == '__main__':
    main()
