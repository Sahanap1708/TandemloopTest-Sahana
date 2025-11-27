if __name__ == "__main__":
    nums_input = input("Enter numbers separated by commas: ")
    nums = list(map(int, nums_input.split(",")))
    
    result = {i: sum(1 for num in nums if num % i == 0) for i in range(1, 10)}
    print("Output:", result)
