import math

def main():
    n = int(input())
    ans = 10**18

    for r  in range(1, int(math.isqrt(n)) * 2 + 3):
        stud_in_row = n//r
        row1 = n%r 
        row2 = r-row1 

        if row1==0:
            max_in_row = stud_in_row
        elif abs(row1-row2) <=1:
            max_in_row = stud_in_row+1
        else:
            continue


        ans = min(ans, abs(r-max_in_row))

    print(ans)

if __name__ == "__main__":
    main()