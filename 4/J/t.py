from collections import deque


def push_min(q: deque, x: int) -> None:
    while q and q[-1] > x:
        q.pop()
    q.append(x)


def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    q = deque()

    for i in range(k):
        push_min(q, a[i])

    ans = [q[0]]

    for i in range(k, n):
        if q[0] == a[i - k]:
            q.popleft()

        push_min(q, a[i])
        ans.append(q[0])

    print(*ans)


if __name__ == "__main__":
    main()