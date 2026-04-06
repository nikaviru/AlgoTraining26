# 1.1 Сколькими способами можно выбрать подотрезок так, 
# чтобы число типов в нем было одинаковым
# То есть считаем префиксную сумму и смотрим, 
# сколько раз она уже встречалась
def main():
    n = int(input())

    data = input().strip()
    cnter = {0:1}
    nowsum = 0
    count = 0
    for val in data:
        if val =='a':
            nowsum-=1
        else:
            nowsum+=1
        count += cnter.get(nowsum, 0)
        cnter[nowsum] = cnter.get(nowsum, 0) + 1
    
    print(count)

if __name__ == '__main__':
    main()
