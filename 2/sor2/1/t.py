import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())

    LEFT = -(10**18)
    RIGHT = +(10**18)

    for _ in range(n):
        x, d = map(int, input().split())
        LEFT = max(LEFT, x-d)
        RIGHT = min(RIGHT, x+d)

    if LEFT>RIGHT:
        print(-1)
    else:
        print(RIGHT)
    
    
if __name__ == '__main__':
    main()
