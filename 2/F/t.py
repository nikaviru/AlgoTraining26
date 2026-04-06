import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n= int(input())

    syns = {}
    for _ in range(n):
        a, b = input().strip().split()
        syns[a] = b
        syns[b] = a 
    
    word = input().strip()

    print(syns[word])

    

if __name__ == '__main__':
    main()
