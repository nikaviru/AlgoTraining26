import sys
def remcifra(digits):
    # Проверим, можно ли удалить

    need = [0] * 10
    for d in digits:
        need[d] += 1

    for d in range(10):
        if num_counter[d]  < need[d]:
            return False 
    # Удаляем
    for d in digits:
        num_counter[d]-=1
    return True 

num_counter = [0] * 10

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    s = input().strip()
    summ = 0

    for ch in s:
        cifra = ord(ch) - ord('0')
        num_counter[cifra]+=1
        summ+=cifra

    removeto = summ% 3
    if removeto == 1:
        if not remcifra([1]) and not remcifra([4]) and not remcifra([7]):
            remcifra([2,2]) or remcifra([2,5]) or remcifra([2,8]) or remcifra([5,5]) or remcifra([5,8]) or remcifra([8,8])
    elif removeto == 2:
        if not remcifra([2]) and not remcifra([5]) and not remcifra([8]):
            remcifra([1,1]) or remcifra([1,4]) or remcifra([1,7]) or remcifra([4,4]) or remcifra([4,7]) or remcifra([7,7])
    
    ans = []

    for cifra in range(9, -1, -1):
        ans.append(str(cifra) * num_counter[cifra])
    

    print(''.join(ans))
    
if __name__ == '__main__':
    main()
