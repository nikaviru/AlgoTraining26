# G Есть монотонный список расстояний. Нужно найти количество 
# отрезков, чтобы концы отличалис на r или больше
def main():
    n, r = map(int, input().split())
    data = list(map(int, input().split()))
    right = 0
    cnt = 0
    for left in range(n):
        while right < n and data[right] - data[left] <=r:
            right+=1
        cnt+=n-right
    print(cnt)

if __name__ == '__main__':
    main()
