import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    P, V = map(int, input().split())

    Q, M = map(int, input().split())


    # print(P, V, Q, M)
    # print(counter(P-V, P+V))
    # print(counter(Q-M, Q+M))

    L, R = max(P-V, Q-M), min(P+V, Q+M)

    cnt = counter(P-V, P+V) + counter(Q-M, Q+M)
    if L <= R:
        cnt -= counter(L, R)

    print(cnt)
    


def counter(left, right):
    assert left <= right
    return right - left+1


if __name__ == '__main__':
    main()
