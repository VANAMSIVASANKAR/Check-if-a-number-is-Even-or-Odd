Check if a number is Even or Odd
def check_even_odd(num):
  if num%2==0:
    print(f"{num} is Even")
  else:
    print(f"{num} is Odd")

# Get input from the user
try:
  user_input = int(input("Enter a number: "))
  check_even_odd(user_input)
except ValueError:
  print("Invalid input. Please enter an integer.")