import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    data = list(map(int, input().split()))

    if len(data) == 2:
        print(*sorted(data))
        return 
    # print(' '.join(data))

    
    a, b = data[:2]
    if b < a: a,b = b,a 
    c, d = data[:2]
    if d<c: c,d = d,c

    # print(a,b,c,d)

    for n in data[2:]:
        if n <= a: 
            b=a
            a=n
        elif n<b: b=n 

        if n >= d: 
            c=d
            d=n
        elif n>c: c=n

    maxx = max(a*b, c*d)
    if a*b == maxx:
        print(a,b)
    elif c*d == maxx:
        print(c,d)
    # print(max(a*b, c*d, a*c, b*d)) 


    
    

if __name__ == '__main__':
    main()
