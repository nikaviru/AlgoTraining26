import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    
    data = input().strip()
    
    x,y = 0,0

    visited = {(0,0): 1}

    moves = {
        'U':(0,1),
        'R':(1,0),
        'D':(0, -1),
        'L':(-1, 0),
    }

    for c in data:
        dx, dy = moves[c]
        x+=dx 
        y+=dy 
        visited[(x,y)] = visited.get((x,y), 0) + 1 

    print(sum(cnt > 1 for cnt in visited.values()))


    

if __name__ == '__main__':
    main()
