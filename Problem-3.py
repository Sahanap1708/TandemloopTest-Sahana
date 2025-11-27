if __name__ == "__main__":
    n = int(input("Enter a number: "))
    count = n if n % 2 != 0 else n - 1
    series = [2*i + 1 for i in range(count)]
    print("Output:", ", ".join(map(str, series)))
