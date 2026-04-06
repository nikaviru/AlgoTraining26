import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n = int(input())
    words = [input() for _ in range(n)]
    m = len(words[0])
    
    # Trie в массивах:
    # next[v] = dict: символ -> номефр сына
    # cnt[v] = сколько слов проходит через вершину
    # depth[v] = глубина вершины

    nexts = [{}]
    cnt = [0]
    depth = [0]

    for w in words:
        v = 0
        cnt[v] += 1
        for ch in w:
            if ch not in nexts[v]:
                nexts[v][ch] = len(nexts)
                nexts.append({})
                cnt.append(0)
                depth.append(depth[v] + 1)
            v = nexts[v][ch]
            cnt[v] += 1
    bad = [False] * (m+1)

    for v in range(len(nexts)):
        d =depth[v]

        if cnt[v] % 2 == 1:
            bad[d] = True 

    ans = 0
    for k in range(m+1):
        if not bad[k]:
            ans = k 
    print(ans)



if __name__ == '__main__':
    main()
