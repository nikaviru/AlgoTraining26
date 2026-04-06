import sys
from collections import Counter

def match_dicts(dict1, dict2):
    matches = 0
    for c in dict1:
        if c in dict2 and dict1[c]==dict2[c]:
            matches+=1
    return matches

def modify_dicts(s_dict, w_dict, symbol, count_modifier):
    ans=0
    if symbol not in s_dict:
        s_dict[symbol]=0
    if symbol in w_dict and s_dict[symbol] == w_dict[symbol]:
        ans=-1
    s_dict[symbol] += count_modifier
    if symbol in w_dict and s_dict[symbol] == w_dict[symbol]:
        ans=1
    return ans


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    len_w, len_s = map(int, input().split())

    w = input().strip()
    s = input().strip()

    w_dict = Counter(w)
    s_dict = Counter(s[:len_w])

    matching_letters = match_dicts(w_dict, s_dict)

    occurences=  0 
    if matching_letters == len(w_dict):
        occurences+=1 
    for i in range(len_w, len_s):
        matching_letters += modify_dicts(s_dict,w_dict,s[i-len_w], -1)
        matching_letters += modify_dicts(s_dict,w_dict,s[i], +1)
        if matching_letters==len(w_dict):
            occurences+=1
    print(occurences)



if __name__ == '__main__':
    main()
