import pandas as pd

cusines = pd.read_csv('dataset/cuisine_metadata.csv')


def all_cuisines():
    return cusines['cuisine'].tolist()