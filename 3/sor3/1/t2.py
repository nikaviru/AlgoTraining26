import sys
import math

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())

    ans = 10**18

    for r in range(1, int(math.sqrt(n)) + 2):
        m = (n+r-1)//r 
        if r*(m-1) < n <= r*m:
            ans = min(ans, abs(r-m))
    

if __name__ == '__main__':
    main()
