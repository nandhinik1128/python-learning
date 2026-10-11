def get_min(arr):
  if not arr:
    return None
  min_element = arr[0]
  for num in arr:
    if num < min_element:
      min_element = num
  return min_element


# Example usage:
my_array = [15, 8, 23, 4, 42]
print(get_min(my_array))  # Output: 4
