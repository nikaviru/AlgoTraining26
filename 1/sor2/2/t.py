import sys

def zfols(prost, paket):
    count =0

    while prost > paket:
        prost = (prost+1)//2
        count +=1 

    return count


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n, m, w, h = map(int, input().split())

    varik1 = zfols(n, w) + zfols(m, h)
    varik2 = zfols(n, h) + zfols(m, w)

    print(min(varik1, varik2))



if __name__ == '__main__':
    main()
