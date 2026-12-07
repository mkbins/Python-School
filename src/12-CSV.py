import pandas as pd

# import csv

# with open("./res/username.csv", "r", encoding="UTF-8") as db:
#     reader = csv.reader(db)
#     for row in reader:
#         print(row)

# df = pd.read_csv("./res/username.csv", names=["user", "id", "fn", "ln"])
df = pd.read_csv("./res/username.csv")

# print(df.sort_values(by="Identifier", inplace=True))
# print(df.sort_values(by="Identifier"))

# print(df.shape)

# print(df.loc[2, "First name"])
# print(df.iloc[2, 2])

print(df.iloc[:, 1])
