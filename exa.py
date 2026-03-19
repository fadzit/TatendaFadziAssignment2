# Function to generate and print the pyramid
def print_pyramid(n):
    for i in range(1, n + 1):  # loop through rows

        for s in range(n - i):  # leading spaces for centering
            print(" ", end="")

        for j in range(1, i + 1):  # increasing numbers
            print(j, end="")

        for j in range(i - 1, 0, -1):  # decreasing numbers
            print(j, end="")

        print()  # move to next line


# Function to validate user input
def get_valid_input():
    while True:
        try:
            n = int(input("Enter a positive integer: "))  # ask for input
            if n > 0:  # check validity
                return n
            else:
                print("Please enter a number greater than 0.")
        except ValueError:  # handle non-integer input
            print("Invalid input. Please enter a valid integer.")


# Main function to organize the program
def main():
    n = get_valid_input()  # get valid input
    print_pyramid(n)  # generate pyramid


# Run the program
main()
