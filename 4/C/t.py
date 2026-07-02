# Найти непустой отрезок максимальной длины
# Просто считаем макс сумму и минпреф
def main():

    n = int(input())
    a = list(map(int, input().split()))

    prefix = [0] * (n+1)
    for i in range(1, n+1):
        prefix[i] = prefix[i-1] + a[i-1]

    minpref = prefix[0]
    maxsum = sum(a)
    for val in prefix[1:]:
        maxsum = max(maxsum, val-minpref)
        minpref = min(minpref, val)

    print(maxsum)

if __name__ == '__main__':
    main()
