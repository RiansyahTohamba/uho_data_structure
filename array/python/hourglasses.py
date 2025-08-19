def hourglassSum(arr):
    len_hourglass = 3  # Hourglass shape is 3x3
    max_loop = (len(arr) - len_hourglass) + 1  # Calculate the maximum loop for hourglass
    print(f"len(arr) = {len(arr)}")
    print(f"len_hourglass = {len_hourglass} x {len_hourglass}")
    print(f"maka max_loop = {max_loop}")
    max_val = -63  # Minimum possible value for hourglass sum
    for i in range(max_loop):  # Loop through rows
        for j in range(max_loop):  # Loop through columns
            # Calculate the hourglass sum
            top = arr[i][j] + arr[i][j+1] + arr[i][j+2]
            middle = arr[i+1][j+1]
            bottom = arr[i+2][j] + arr[i+2][j+1] + arr[i+2][j+2]
            
            hourglass = top + middle + bottom
            
            # Update max_val if the current hourglass is larger
            if hourglass > max_val:
                max_val = hourglass
            print(f"iterasi ke {i} {j}, nilai arr[{i+2}][{j+2}] = {arr[i+2][j+2]}")
            print(f"iterasi ke {i} {j}, nilai hourglass = {hourglass}, nilai max = {max_val}")

    return max_val

arr = [
    [1,1,1,0,0,0,1,2,3],
    [0,1,0,0,0,0,1,2,3],
    [1,1,1,0,0,0,1,2,3],
    [0,0,2,4,5,0,1,2,3],
    [0,0,0,2,0,0,1,2,3],
    [0,0,1,2,4,0,1,2,3],
    [0,0,1,2,4,0,1,2,3],
    [0,0,1,2,4,0,1,2,3],
    [0,0,1,2,4,0,1,2,3]
]

print(hourglassSum(arr))
