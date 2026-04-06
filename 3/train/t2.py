# Сплоченная команда
players = []
best_sum = nowsum = 0
last = 0
for first in range(players):
    while last < len(players) and \
        (last==first or players[first]+players[first+1] >= players[last]):
        nowsum+=players[last]
        last+=1
    best_sum = max(best_sum, nowsum)
    nowsum-=players[first]
    