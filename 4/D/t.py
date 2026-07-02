# Нужно вывести количество номеров машин таких, 
# что их сумма =k
def main():
    n, k = map(int, input().split())
    data = list(map(int,input().split()))

    cnter = {0:1}
    nowsum=0
    count = 0
    for val in data:
        nowsum +=val 
        count += cnter.get(nowsum-k, 0)
        cnter[nowsum] = cnter.get(nowsum, 0) + 1
    
    print(count)

if __name__ == '__main__':
    main()
