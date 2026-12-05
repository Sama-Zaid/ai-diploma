# Task 1
def sum_digits(number):
  if number < 10 :
    return number
  last_digit = number % 10
  remaining = number // 10

  return last_digit + sum_digits(remaining)

d_Number = int(input("Enter The Number : "))
print(f"The Sum of Digits = {sum_digits(d_Number)}")  


# Task 2
def binary_search(ls, target, low=0, high=None):
    if high is None:
        high = len(ls) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if ls[mid] == target:
        return mid
    
    elif ls[mid] < target:
        return binary_search(ls, target, mid + 1, high)
    
    else:
        return binary_search(ls, target, low, mid - 1)


arr = [2 , 5 , 8 , 12 , 16 , 23 , 38 ]

search_key = int(input("\nEnter the Number You are Searching for : "))
print(f"The Number Exist at Index : {binary_search(arr , search_key)}")