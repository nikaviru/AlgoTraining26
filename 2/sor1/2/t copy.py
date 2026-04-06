import sys
from collections import Counter
sys.setrecursionlimit(10**8)

def can_pair(words, k):
    if k==0:
        return True
    prefixes = Counter(w[:k] for  w in words)
    print(k, prefixes)
    return all(v%2 == 0 for v in prefixes.values())

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())

    words = [input().strip() for _ in range(n)]

    word_len = len(words[0])

    low, hight = 0, word_len

    answer = 0
    while low <= hight:
        mid = (low + hight)//2
        if can_pair(words, mid):
            answer = mid
            low = mid+1
        else:
            hight = mid-1
    print(answer)

if __name__ == '__main__':
    main()
