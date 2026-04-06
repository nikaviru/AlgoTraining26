import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    
    data = list(map(int, input().split()))

    s = set()
    for val in data:
        s.add(val)

    print(len(s))
    

if __name__ == '__main__':
    main()
