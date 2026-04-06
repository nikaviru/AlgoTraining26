# Префиксные суммы. Просто Префиксные суммы
def main():    
    cases = int(input())

    answer = []

    for  _ in range(cases):
        n, d = map(int, input().split())

        terp = [0] * n 
        wait = 0

        for i in range(n):
            t,k = map(int, input().split())
            terp[i] = t - wait 
            wait+=k
        best_pos = n+1 
        anmin = 10**18 

        for i in range(n-1, -1, -1):
            anmin = min(anmin, terp[i])
            if anmin>=d:
                best_pos = i+1 
        answer.append(str(best_pos))
    
    
    print('\n'.join(answer))
    

if __name__ == '__main__':
    main()
