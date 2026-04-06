# Вывод сумм на нескольких отрезках. 
# Концы отрезков меняются автоматически по входных даннам
def main():

    n = int(input())
    a = list(map(int, input().split()))
    q = int(input())
    x0 = int(input())

    prefix = [0] * (n+1)
    for i in range(1, n+1):
        prefix[i] = prefix[i-1] + a[i-1]
    
    x1 = (11173* x0 + 1) % 1000000007
    sum = 0
    for _ in range(q):
        x0t, x1t = x0 % n, x1%n 
        L, R = min (x0t, x1t), max(x0t, x1t)
        sum = (sum + prefix[R+1]-prefix[L]) % 1000000007
        x0 = (11173* x1 + 1) % 1000000007
        x1 = (11173* x0 + 1) % 1000000007
    print(sum)

if __name__ == '__main__':
    main()
