
def knapsack(weights, values, capacity):
    n = len(weights)

    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):

            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] +
                    dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


print("0/1 KNAPSACK PROBLEM")

n = int(input("Enter number of items: "))

weights = []
values = []

for i in range(n):
    print(f"\nItem {i + 1}")
    weight = int(input("Enter weight: "))
    value = int(input("Enter value: "))

    weights.append(weight)
    values.append(value)

capacity = int(input("\nEnter knapsack capacity: "))

result = knapsack(weights, values, capacity)

print("\nMaximum value:", result)
