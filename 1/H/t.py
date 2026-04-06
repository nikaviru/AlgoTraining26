import sys

def PNS():
    print("NO SOLUTION")

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    a = int(input())
    b = int(input())
    c = int(input())
    
    if c<0:
        PNS()
        return
    if a==0:
        if c*c-b == 0:
            print("MANY SOLUTIONS")
        else:
            PNS()
        return
    if (c*c-b) % a != 0:
        PNS()
        return
    
    print((c*c-b) // a)
        

if __name__ == '__main__':
    main()
