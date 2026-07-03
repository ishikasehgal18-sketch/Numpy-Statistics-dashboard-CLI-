import numpy as np
from statistics import mode, StatisticsError

print("=" * 50)
print("      NUMPY STATISTICAL DASHBOARD")
print("=" * 50)

# User Input
numbers = list(map(float, input("\nEnter numbers separated by space: ").split()))

data = np.array(numbers)

while True:

    print("\n========== MENU ==========")
    print("1. Display Dataset")
    print("2. Mean")
    print("3. Median")
    print("4. Mode")
    print("5. Maximum")
    print("6. Minimum")
    print("7. Sum")
    print("8. Standard Deviation")
    print("9. Variance")
    print("10. Percentiles")
    print("11. Sort Data")
    print("12. Unique Values")
    print("13. Dataset Size")
    print("14. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("\nDataset:")
        print(data)

    elif choice == "2":
        print("\nMean =", np.mean(data))

    elif choice == "3":
        print("\nMedian =", np.median(data))

    elif choice == "4":
        try:
            print("\nMode =", mode(data))
        except StatisticsError:
            print("\nNo unique mode found.")

    elif choice == "5":
        print("\nMaximum =", np.max(data))

    elif choice == "6":
        print("\nMinimum =", np.min(data))

    elif choice == "7":
        print("\nSum =", np.sum(data))

    elif choice == "8":
        print("\nStandard Deviation =", np.std(data))

    elif choice == "9":
        print("\nVariance =", np.var(data))

    elif choice == "10":
        print("\n25th Percentile =", np.percentile(data, 25))
        print("50th Percentile =", np.percentile(data, 50))
        print("75th Percentile =", np.percentile(data, 75))

    elif choice == "11":
        print("\nSorted Data:")
        print(np.sort(data))

    elif choice == "12":
        print("\nUnique Values:")
        print(np.unique(data))

    elif choice == "13":
        print("\nDataset Size =", data.size)

    elif choice == "14":
        print("\nThank you for using NumPy Statistical Dashboard!")
        break

    else:
        print("\nInvalid Choice! Please try again.")