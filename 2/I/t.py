import sys
from collections import Counter

def PNS():
    print("NO SOLUTION")

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """ 
    n = input()
    s = input().strip()

    freq = Counter(s)
    
    left = []
    center = ''
    
    # Собираем левую половину из букв в алфавитном порядке
    for letter in sorted(freq.keys()):
        # Добавляем половину от четного количества
        left.append(letter * (freq[letter] // 2))
    
    # Ищем наименьшую букву для центра (с нечетным количеством)
    for letter in sorted(freq.keys()):
        if freq[letter] % 2 == 1:
            center = letter
            break
    
    left_part = ''.join(left)
    right_part = left_part[::-1]
    
    result = left_part + center + right_part
    print(result)

        

if __name__ == '__main__':
    main()
