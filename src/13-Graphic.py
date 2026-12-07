import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("./res/username.csv")
sns.lineplot(x="First name", y="Tokens", data=df)
# box, scatter, line, bar

tokens = df["Tokens"].sum()
print(f"The total of tokens is {tokens}")

plt.show()


def read_csv_in_chunks(file_path, chunk_size=5):
    """
    Reads a CSV file in chunks and returns a generator of DataFrames.

    :param file_path: Path to the CSV file.
    :param chunk_size: Number of rows per chunk.
    :return: Generator of DataFrames.
    """
    for i, chunk in enumerate(pd.read_csv(file_path, chunksize=chunk_size)):
        print(f"Chunk #{i}")
        print(chunk)
