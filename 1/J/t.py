import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())
    ans = []
    for i in range(n):
        x1, y1,x2, y2,x3, y3,x4, y4= (map(int, input().split()))
        if (
            (x1+x2 == x3+x4 and y1+y2 == y3+y4) or
            (x1+x3 == x2+x4 and y1+y3 == y2+y4) or
            (x1+x4 == x2+x3 and y1+y4 == y2+y3) 
        ):
            ans.append("YES")
        else:
            ans.append("NO")

    print(*ans, sep='\n')

if __name__ == '__main__':
    main()
