import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    data = list(map(int, input().split()))
    shops = []
    for i ,x in enumerate(data):
        if x==2:
            shops.append(i)
    ans=0
    j=0 

    for i, val in enumerate(data):
        if val != 1:
            continue
        while j+1<len(shops) and abs(shops[j+1] - i) <= abs(shops[j]-i):
            j+=1
        ans = max(ans, abs(shops[j]-i)) 
    print(ans)
    

if __name__ == '__main__':
    main()
