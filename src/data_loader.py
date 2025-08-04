import pandas as pd


class DataLoader:

    @classmethod
    def load_csv(cls, file_path):
        return pd.read_csv(file_path)