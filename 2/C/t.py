import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    
    with open('input.txt','r') as f:
        s1 = set(map(int, f.readline().split()))
        inter = set()

        for el in map(int, f.readline().split()):
            if el in s1:
                inter.add(el)
        del s1

    
    with open('output.txt', 'w') as f:
        ans = list(inter)
        ans.sort()
        f.write(' '.join(map(str, ans)))

    

if __name__ == '__main__':
    main()
