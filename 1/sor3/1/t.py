import sys

def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    line = input().strip()

    words = line.split()
    # print(words)
    results = []
    for word in words:
        # print(word)
        start = 0
        while start < len(word) and word[start]=='\'':
            start+=1

        end = 0
        while end < len(word) and word[len(word) - 1 - end] == '\'':
            end+=1

        # print(word[2*start:len(word) - 2*end])
        results.append(word[2*start:len(word) - 2*end])
    
    # print(results)
    print(''.join(results))

    # print(data)
    
if __name__ == '__main__':
    main()
