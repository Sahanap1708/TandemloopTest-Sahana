if __name__ == "__main__":
    n = int(input("Enter a number: "))
    series = [2*i + 1 for i in range(n)]
    print("Output:", ", ".join(map(str, series)))
