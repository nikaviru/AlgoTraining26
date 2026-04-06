# 1.2Нужно найти окно чтобы там было ровно 2 типа конфет. 
# Выбрать максимальное из них
def main():

    n = int(input())
    k=2
    data = list(map(int, input().split()))

    l, r = 0,0
    d = dict()
    typecnt = 0
    bestlen = 0
    for l in range(n):
        while r < n and (typecnt <  k or data[r] in d):
            val = data[r]
            d[val] = d.get(val, 0) + 1
            if d[val] == 1:
                typecnt+=1
            r+=1
        if typecnt == k and r-l > bestlen:
            bestlen = r-l 
        
        d[data[l]] -= 1 
        if d[data[l]] == 0:
            del d[data[l]]
            typecnt -= 1

    print(bestlen) 
    
if __name__ == '__main__':
    main()
