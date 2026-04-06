import math

def main():
    
    n = int(input())
    data  = list(map(int, input().split()))

    marked = [False] * n 
    for i in range(n):
        curdish = data[i]-1
        k = (i-curdish) % n 
        marked[k] = True 
    
    for k in range(n):
        if not marked[k]:
            print(k)
            return 
    print(-1)

if __name__ == "__main__":
    main()