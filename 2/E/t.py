import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    
    n = int(input())

    s = set()
    for _ in range(n):
        a,b = map(int, input().split())
        if a == n-b-1 and (a, b) not in s:
            s.add((a,b))
    
    print(len(s))
    

if __name__ == '__main__':
    main()
