# 1. Bubble Sort - Student Names
def bubble_sort(names):
    n = len(names)
    swapped = True
    while swapped:
        swapped = False
        for i in range(n - 1):
            if names[i] > names[i + 1]:
                names[i], names[i + 1] = names[i + 1], names[i]
                swapped = True
    return names

# 2. Insertion Sort - Test Scores
def insertion_sort(scores):
    for i in range(1, len(scores)):
        key = scores[i]
        j = i - 1
        while j >= 0 and key < scores[j]:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = key
    return scores

# 3. Quick Sort - Book Prices
recursive_calls = 0

def quick_sort(prices):
    global recursive_calls
    recursive_calls += 1

    if len(prices) <= 1:
        return prices

    pivot = prices[len(prices) // 2]
    left = [x for x in prices if x < pivot]
    middle = [x for x in prices if x == pivot]
    right = [x for x in prices if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

# Main Program (Menu)
def main():
    while True:
        print("\n Sorting Algorithms Menu ")
        print("1. Bubble Sort - Sort Student Names")
        print("2. Insertion Sort - Sort Test Scores")
        print("3. Quick Sort - Sort Book Prices")
        print("4. Exit program")

        choice = input("Enter your choice (1-4): ")

        # Bubble Sort
        if choice == "1":
            names = ["Sangay", "Phuntshok", "pema", "Lhazin", "Deki",
                     "Yangdon", "Jigme", "Dawa", "chezom", "Zangpo",
                     "Lham", "Dophu", "Namgay", "Phurba", "Dorji"]

            print("Original names:", names)
            sorted_names = bubble_sort(names.copy())
            print("Sorted names:", sorted_names)

        # Insertion Sort
        elif choice == "2":
            scores = [88, 56, 99, 45, 78, 54, 73, 83, 81, 69,
                      90, 87, 49, 93, 71, 89, 57, 80, 69, 62]

            print("Original scores:", scores)
            sorted_scores = insertion_sort(scores.copy())
            print("Sorted scores:", sorted_scores)

            print("Top 5 Scores:")
            for i in range(5):
                print(f"{i+1}. {sorted_scores[-(i+1)]}")

        # Quick Sort
        elif choice == "3":
            prices = [490, 247, 690, 222, 890, 560, 345, 780,
                      989, 899, 320, 112, 345, 909, 510]

            print("Original prices:", prices)

            global recursive_calls
            recursive_calls = 0

            sorted_prices = quick_sort(prices.copy())

            print("Sorted prices:", sorted_prices)
            print("Recursive calls:", recursive_calls)

        elif choice == "4":
            print("Thank you La!")
            break

        else:
            print("Invalid choice. Try again.")

        # Ask if user wants to perform another sort
        while True:
            again = input("\nWould you like to perform another sort? (y/n): ").lower()
            if again == "y":
                break  # Go back to main menu
            elif again == "n":
                print("\nReturning to the main menu...")
                break  # Also go back to main menu instead of exiting
            else:
                print("Invalid input! Please enter 'y' or 'n'.")

# Run the program
main()
