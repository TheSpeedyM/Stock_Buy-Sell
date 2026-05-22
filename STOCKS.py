def calculate_profits(arr, arr_size):
    profits = 0
    for i in range(1, arr_size):
        if arr[i] > arr[i-1]:
            profits += arr[i] - arr[i-1]
    return profits

prices = [250,320,450,570,800,50, 1000,2]
profits = calculate_profits(prices, len(prices))
print("max profit", profits)