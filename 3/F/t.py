# F Есть два списка. Нужно найти минимальную разницу между ними
def main():
    n = int(input())
    d1 = list(map(int, input().split()))
    m = int(input())
    d2 = list(map(int, input().split()))

    i, j, bcur1, bcur2 = 0,0,0,0
    best_diff = abs(d1[0] - d2[0])

    while i<n and j < m:
        diff = abs(d1[i] - d2[j])

        if diff < best_diff:
            best_diff = diff
            bcur1, bcur2 = i, j 
        if d1[i] < d2[j]: i+=1
        elif d1[i] > d2[j]: j+=1 
        else:  break

    print(d1[bcur1], d2[bcur2])

if __name__ == '__main__':
    main()
