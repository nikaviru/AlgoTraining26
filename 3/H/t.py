# H Поездаем сырки с двух сторон списка.
# Необходимо оптимизировать разницу съеденных сырков
def main():
    n = int(input())

    data = list(map(int, input().split()))

    l, r = 0, n-1
    bl, br = 0, n-1

    v, m = data[0], data[-1]
    bdiff = abs(data[0] - data[-1])
    while l + 1 < r:
        if v < m:
            l+=1
            v+=data[l]
        elif v>m:
            r-=1
            m+=data[r]
        else:
            break 
        if abs(v-m) < bdiff:
            bdiff = abs(v-m)
            bl, br = l, r 
    print(bdiff, bl+1, br+1)

if __name__ == '__main__':
    main()
