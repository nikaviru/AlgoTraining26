import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    
    data = list(map(int, input().split()))
    # print(data)
    s = set()
    # print(len(data))
    for val in data:
        if val in s:
            print("YES")
        else:
            print("NO")
        s.add(val)

    

if __name__ == '__main__':
    main()
