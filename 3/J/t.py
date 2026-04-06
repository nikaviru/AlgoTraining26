# J Найти максимальную подстроку данной строки, 
# чтобы каждый символ встречался в ней не более k раз
def main():
    n, k = map(int, input().split())
    data = input().strip()

    l, r = 0,0
    d = dict()
    al, ar = 0,0
    bestlen = 0
    for l in range(n):
        while r < n and d.get(data[r], 0)<k :
            val = data[r]
            d[val] = d.get(val, 0) + 1
            r+=1
        if r-l > bestlen:
            al, ar = l, r
            bestlen = r-l 
        d[data[l]] -= 1 
    print(bestlen, al+1) 

if __name__ == '__main__':
    main()
