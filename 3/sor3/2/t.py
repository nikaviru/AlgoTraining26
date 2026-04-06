# Найти непустой отрезок максимальной длины
# Просто считаем макс сумму и минпреф
def main():

    n,k = map(int, input().split())
    data = list(map(int, input().split()))

    
    pref = 0
    answer = 0

    b1, b1mod = 0, 0
    b2, b2mod = 10**30, -1 

    for x in data:
        pref += x 
        r = pref % k 

        if b1mod !=r:
            answer = max(answer, pref - b1)
        elif b2mod != -1:
            answer = max(answer, pref - b2)

        if r == b1mod:
            if pref < b1:
                b1 = pref 
        elif pref < b1:
            b2, b2mod = b1, b1mod 
            b1, b1mod = pref, r 
        elif r == b2mod:
            if pref < b2:
                b2 = pref 
        elif pref < b2:
            b2, b2mod = pref, r 

    print(answer )

if __name__ == '__main__':
    main()
