nums = [1, 2, 3, 4, 5]  # This is a simple list containing integers
letters = ("a", "b", "c", "d", "e")  # This is a simple tuple containing characters

print(nums)  # This is possible: nums[0] (accessing the first element)
print(letters)  # This is possible: letters[1] (accessing the second element)

random_items = {"a", "b", 1, 2, False}  # This is a set containing mixed data types
print(random_items)  # This is not possible: random_items[2] (no index)

sample_data = {
    "name": "Eduardo",
    "age": 20,
    "langs": ["python", "javascript", "html", "css"],
}  # This is a dictionary containing data with keys and values
print(sample_data)
