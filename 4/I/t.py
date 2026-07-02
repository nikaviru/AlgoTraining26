from collections import deque


def main():

    
    first = deque(map(int, input().split()))
    second = deque(map(int, input().split()))

    cnt = 0
    # print(first, second)

    while first and second and cnt<10**6:

        a, b = first.popleft(), second.popleft()

        if (a==0 and b==9) :
            first.append(a)
            first.append(b)

        elif a==9 and b==0:
            second.append(a)
            second.append(b)
        elif a>b:
            first.append(a)
            first.append(b)
        else:
            second.append(a)
            second.append(b)

        # print(first, second)

        cnt += 1

    if cnt == 10**6:
        print('botva')
    elif first:
        print('first', cnt)
    else :
        print('second', cnt)


if __name__ == '__main__':
    main()
