import sys




def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    s = input().strip()
    n = len(s)

    pos_start = [[] for _ in range(26)]
    # Позиции в которых начинаются буквы
    for i, ch in enumerate(s):
        pos_start[ord(ch) - ord('a')].append(i)
    max_freq = max(len(v) for v in pos_start)

    MOD = 10**9 + 7
    BASEUS = 911382323

    prefix_hash = [0]*(n+1)
    base_pow = [1] * (n+1)

    for i in range(n):
        x = ord(s[i]) - ord('a') + 1

        prefix_hash[i+1] = (prefix_hash[i] * BASEUS + x) % MOD 
        base_pow[i+1] =(base_pow[i] * BASEUS) % MOD

    def get_hash(l, r):
        return (prefix_hash[r] - prefix_hash[l] * base_pow[r-l]) % MOD 
    
    def check(v, length):
        if v[-1] + length > n:
            return False 
        
        for i in range(len(v) -1):
            if v[i] +  length > v[i+1]:
                return False 
            
        first = get_hash(v[0], v[0] + length)
        for start in v[1:]:
            if get_hash(start, start + length) != first:
                return False 
        return True 
    
    answer = 1

    for v in pos_start:
        if len(v) != max_freq:
            continue
        right = n-v[-1]
        for i in range(len(v) - 1):
            right = min(right, v[i+1] - v[i])
        left = 1
        best = 1

        while left <= right:
            mid = (left+  right)  // 2
            if check(v, mid):
                best = mid
                left = mid+1
            else:
                right = mid-1 
        answer = max(answer, best)
    print(answer)

if __name__ == '__main__':
    main()
