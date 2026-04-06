# Префиксные суммы. Просто Префиксные суммы
def main():    
    n = int(input())
    answer = []
    nowsum = 0
    for val in map(int, input().split()):
        nowsum+= val
        answer.append(nowsum)

    print(*answer)
    

if __name__ == '__main__':
    main()
