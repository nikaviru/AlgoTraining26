import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    n, m = map(int, input().split())

    events = []
    for _ in range(n):
        l, r,x = map(int, input().split())
        if l%2 == 1:
            odd_add = x 
            event_add= -x 
        else:
            odd_add = -x
            event_add = x 
        events.append((l, odd_add, event_add))
        events.append((r+1, -odd_add, -event_add))

    queries = []
    for i in range(m):
        p = int(input())
        queries.append((p,i))

    events.sort()

    ans = [0]*m 
    curr_odd = 0
    curr_even = 0 

    q=0
    e = 0

    while e < len(events):
        pos = events[e][0]
        while q<m and queries[q][0] < pos:
            p, idx = queries[q]
            ans[idx] = curr_odd if p%2 == 1 else curr_even
            q+=1
        while e<len(events) and events[e][0] == pos:
            _, d_odd, d_even = events[e]
            curr_odd+=d_odd
            curr_even += d_even
            e+=1 

        while q<m and queries[q][0] == pos:
            p, idx = queries[q]
            ans[idx]  = curr_odd if p%2 == 1 else curr_even
            q+=1 
    
    while q<m:
        p, idx = queries[q]
        ans[idx] = curr_odd if p%2 == 1 else curr_even
        q+=1

        
    print('\n'.join(map(str, ans)))
            
    
if __name__ == '__main__':
    main()
