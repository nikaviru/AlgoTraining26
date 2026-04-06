import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n, m = map(int, input().split())
    # data = []
    prev_line = ""
    cnter = 0
    for i in range(n):
        tmp = input().strip()
        # data.append(input().strip())
        for j, val in enumerate(tmp):
            if val != '#' :
                if j+1<m and tmp[j+1] != '#':
                    cnter+=1
                if i!=0 and prev_line[j] != '#':
                    cnter+=1
        prev_line = tmp
            
    print(cnter)

    # print(data)
    
if __name__ == '__main__':
    main()
