import sys




def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    s = input().strip()
    n = len(s)

    pos_start = [[] for _ in range(26)]
    for i, ch in enumerate(s):
        pos_start[ord(ch) - ord('a')].append(i)
    max_freq = max(len(v) for v in pos_start)

    ans = 1

    for v in pos_start:
        
        if len(v) != max_freq: continue
        

        cur = 1
        while all(i + cur < n and s[i+cur]==s[v[0] + cur]  for i in v):
            cur+=1
            # print(cur, v)

        # print(cur)
        ans = max(ans, cur)


    
    print(ans)

if __name__ == '__main__':
    main()
