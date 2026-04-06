import sys



def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    s = input().strip()
    n = len(s)
    data = [ord('Z') - ord(c) for c in s]
    summary = sum(data)

    avg = (2*summary + n) // (2*n)
    mindata = min(data)

    answer = min(avg, mindata+1)

    print(chr(ord('Z') - answer))
    
    summ = 0

    
if __name__ == '__main__':
    main()
