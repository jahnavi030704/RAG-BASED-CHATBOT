
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "college_faq.csv"


def load_dataset():

    df = pd.read_csv(DATASET_PATH)

    df = df.dropna()
    df = df.drop_duplicates()

    return df


def prepare_documents(df):

    documents = []

    for index, row in df.iterrows():

        text = (
            f"Question: {row['question']}\n"
            f"Answer: {row['answer']}"
        )

        documents.append(text)

    return documents


if __name__ == "__main__":

    df = load_dataset()

    documents = prepare_documents(df)

    print("Documents Prepared Successfully!")

    for i, doc in enumerate(documents):
        print(f"\nDocument {i+1}:")
        print(doc)

    print("\nTotal Documents:", len(documents))
