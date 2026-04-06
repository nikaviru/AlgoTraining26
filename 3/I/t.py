# I Найти отрезок наименьшей длины, чтобы там было k типов 
def main():

    n, k = map(int, input().split())

    data = list(map(int, input().split()))
    l, r = 0,0
    d = dict()
    typecnt = 0
    al, ar = 0,0
    bestlen = 10**9
    for l in range(n):
        while r < n and typecnt!= k:
            val = data[r]
            d[val] = d.get(val, 0) + 1
            if d[val] == 1:
                typecnt+=1
            r+=1
        if typecnt == k and r-l < bestlen:
            al, ar = l, r
            bestlen = r-l 
        
        d[data[l]] -= 1 
        if d[data[l]] == 0:
            typecnt -= 1
    print(al+1, ar) 

if __name__ == '__main__':
    main()
