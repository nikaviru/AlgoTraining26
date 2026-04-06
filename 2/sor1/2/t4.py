import sys

from collections import Counter
def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())
    words = [input() for _ in range(n)]
    m = len(words[0])
    k=0
    for k in range(1, m):
        cnt = Counter(w[:k] for w in words)
        if not all(v%2 == 0 for v in cnt.values()):
            print(k-1)
            return
    print(k)


if __name__ == '__main__':
    main()