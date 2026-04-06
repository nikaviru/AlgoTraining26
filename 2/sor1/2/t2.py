import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())
    words = [input() for _ in range(n)]

    words.sort()
    ans = len(words[0])
    for i in range(0, n, 2):
        numsym = 0
        while numsym < len(words[i]) and words[i][numsym] == words[i+1][numsym]:
            numsym+=1
        ans = min(ans, numsym)
    print(ans)



if __name__ == '__main__':
    main()
