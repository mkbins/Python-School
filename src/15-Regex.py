import re

text = "The rain in Spain. Today is December 5th"
model = "12ab, ijk, 34c5, aab1ccc2"

res = re.search(r"\d\w+", text)
print(res)
res = re.findall(r"\d{1,2}[a-z]{1,2}\d*", model)
print(res)

text = "Date: 05/12/2026"
pattern = r"\d{1,2}/\d{2}/\d{4}"
res = re.sub(pattern, "hidden date", text)
print(res)
