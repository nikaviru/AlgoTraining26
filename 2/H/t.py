import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """

    accounts = {}


    posit = {}

    for line in sys.stdin:
        line = line.strip()

        parts = line.split()
        command = parts[0]
        
        if command == "DEPOSIT":
            name = parts[1]
            amount = int(parts[2])
            accounts[name] = accounts.get(name, 0) + amount
            
        elif command == "WITHDRAW":
            name = parts[1]
            amount = int(parts[2])
            accounts[name] = accounts.get(name, 0) - amount
            
        elif command == "BALANCE":
            name = parts[1]
            if name in accounts:
                print(accounts[name])
            else:
                print("ERROR")
                
        elif command == "TRANSFER":
            name1 = parts[1]
            name2 = parts[2]
            amount = int(parts[3])
            accounts[name1] = accounts.get(name1, 0) -amount
            accounts[name2] = accounts.get(name2, 0) + amount
            
        elif command == "INCOME":
            percent = int(parts[1])
            for name in list(accounts.keys()):
                if accounts[name] > 0:
                    interest = accounts[name] * percent // 100
                    accounts[name] += interest
                    


    

if __name__ == '__main__':
    main()
