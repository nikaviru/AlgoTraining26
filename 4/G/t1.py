import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n, r = map(int, input().split())
    data = list(map(int, input().split()))
    
    left, right = 0,0
    cnt = 0
    for right in range(n):
        while left < n and data[right] - data[left] >r:
            left+=1
        cnt+=left
    print(cnt)
    

if __name__ == '__main__':
    main()
