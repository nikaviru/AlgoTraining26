# Вывести сумму a_i a_j ak

def main():
    n=int(input())

    data = list(map(int, input().split()))

    prefix = [0]*(n+1)

    for i in range(1, n+1):
        prefix[i] = (prefix[i-1] + data[i-1])%1000000007
    sum = 0
    for i in range(n):
        sum= (sum+ prefix[i]*data[i] * (prefix[n] - prefix[i+1]) + 1000000007) % 1000000007
    print(sum)
    
if __name__ == '__main__':
    main()
