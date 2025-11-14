
# 1. Linear Search Function

def linear_search(student_ids, target):
    comparisons = 0
    for i in range(len(student_ids)):
        comparisons += 1
        if student_ids[i] == target:
            return i + 1, comparisons
    return -1, comparisons



# 2. Binary Search Function
def binary_search(scores, target):
    left = 0
    right = len(scores) - 1
    comparisons = 0

    while left <= right:
        comparisons += 1
        mid = (left + right) // 2

        if scores[mid] == target:
            return mid + 1, comparisons
        elif scores[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1, comparisons



# Main Program (Menu)
def main():
    student_ids = [
        2240211, 2240212, 2240213, 2240214, 2240215, 2240216, 2240217, 2240218, 2240219, 2240220,
        2240221, 2240222, 2240223, 2240224, 2240225, 2240226, 2240227, 2240228, 2240229, 2240230
    ]

    sorted_scores = [
        45, 52, 58, 63, 67, 72, 75, 78, 82, 85,
        88, 90, 92, 95, 98, 100, 103, 105, 108, 110
    ]

    while True:
        print("\n Searching Algorithms Menu")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program")

        choice = input("Enter your choice (1-3): ")

        # Linear Search 
        if choice == "1":
            print("Searching in the list:", student_ids)
            target = int(input("Enter Student ID to search: "))
            position, comparisons = linear_search(student_ids, target)

            if position == -1:
                print(f"Result: Student ID {target} not found")
            else:
                print(f"Result: Student ID {target} found at position {position}")
            print("Comparisons made:", comparisons)

        #  Binary Search
        elif choice == "2":
            print("Sorted scores:", sorted_scores)
            target = int(input("Enter score to search: "))
            position, comparisons = binary_search(sorted_scores, target)

            if position == -1:
                print(f"Result: Score {target} not found")
            else:
                print(f"Result: Score {target} found at position {position}")
            print("Comparisons made:", comparisons)

        #  Exit Program 
        elif choice == "3":
            print("Thank you for using the search program!")
            break

        # Invalid Menu Input 
            print("Invalid choice! Please enter only 1, 2, or 3.")
            continue

        # Ask to perform another search 
        again = input("Would you like to perform another search? (y/n): ").lower()
        if again == "y":
            continue  
        elif again == "n":
            print("Returning to menu...")
            
        else:
            print("Invalid input! Returning to menu...")
           
            

main()
