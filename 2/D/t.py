import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    
    n = int(input())

    all_lang = set()
    common = None 

    for i in range(n):
        mi = int(input())

        current_lang = set()
        for _ in range(mi):
            lang = input().strip()
            current_lang.add(lang)
        if i==0:
            common = current_lang.copy()
        else:
            common &= current_lang

        all_lang |= current_lang
    print(len(common))
    for lang in common:
        print(lang)
    
    print(len(all_lang))
    for lang in all_lang:
        print(lang)

if __name__ == '__main__':
    main()
