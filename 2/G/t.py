import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    

    posit = {}

    for line in sys.stdin:
        cust, prod, quant = line.split()
        if cust not in posit:
            posit[cust] = {}
        posit[cust][prod] = posit[cust].get(prod,0) + int(quant)
    
    for cust in sorted(posit.keys()):
        print(f'{cust}:')
        for prod in sorted(posit[cust].keys()):
            print(f'{prod} {posit[cust][prod]}')
            


    

if __name__ == '__main__':
    main()
