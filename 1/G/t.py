import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    data = list(map(int, input().split()))

    dist = [10**9] * len(data)

    left_mag = -1
    right_mag = -1 

    for i, val in enumerate(data):
        if val == 2:
            left_mag = i 
        elif val == 1 and left_mag != -1:
            dist[i] = i - left_mag 
    for i in range(len(data)-1, -1, -1):
        if data[i] == 2:
            right_mag = i 
        elif data[i] == 1 and right_mag != -1:
            dist[i] = min(dist[i], right_mag-i)  

    ans = 0
    for i, val in enumerate(data):
        if val == 1: ans = max(ans, dist[i])
    print(ans)
    

if __name__ == '__main__':
    main()
