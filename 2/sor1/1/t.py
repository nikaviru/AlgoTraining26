import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n=int(input())

    players = []
    for _ in range(n):
        players.append(input().strip())
    
    scores = {name: 0 for name in players}

    prev_a, prev_b = 0,0

    m = int(input())
    curmax = 0
    curmaxplayer = ""
    for _ in range(m):
        score, name = input().split()
        score_a, score_b = map(int, score.split(':'))
        delta = (score_a-prev_a) + (score_b-prev_b)
        scores[name] += delta
        if scores[name] > curmax:
            curmax = scores[name]
            curmaxplayer = name
        prev_a, prev_b = score_a, score_b 

    print(curmaxplayer, curmax)
 
    
if __name__ == '__main__':
    main()
