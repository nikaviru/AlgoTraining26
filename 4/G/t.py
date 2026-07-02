def main():
    
    n = int(input())

    data = list(map(int, input().split()))

    answer = [-1] * len(data)
    stack = []

    for i, val in enumerate(data):
        while stack and stack[-1][0] > val:
            _, j = stack.pop()
            answer[j] = i

        stack.append((val, i))

    print(*answer)


if __name__ == '__main__':
    main()
