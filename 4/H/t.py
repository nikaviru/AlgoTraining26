

def nearest_right(data) -> list:
    n = len(data)
    answer = [n] * n
    stack = []

    for i, val in enumerate(data):
        while stack and stack[-1][0] > val:
            _, j = stack.pop()
            answer[j] = i
        stack.append((val, i))
    return answer

def nearest_left(data: list):
    n = len(data)
    return list(n-i-1 for i in nearest_right(data[::-1]) [::-1])

def main():
    n, *data = list(map(int, input().split()))

    nearleft = nearest_left(data)
    nearright = nearest_right(data)

    # print(data)
    # print(nearleft)
    # print(nearright)

    answer = 0
    for i, val in enumerate(data):
        width = nearright[i] - nearleft[i] - 1
        answer= max(answer, width * val)

    print(answer)

if __name__ == '__main__':
    main()
