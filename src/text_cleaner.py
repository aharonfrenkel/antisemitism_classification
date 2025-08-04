import string
from typing import Tuple, Self

import pandas as pd


class TextCleaner:
    def __init__(self, data: pd.DataFrame) -> None:
        self._original_data = data
        self._clean_data = data.copy()

    def retrieve_relevant_columns(self, columns: Tuple[str] = ('Biased', 'Text')) -> Self:
        self._clean_data = self._clean_data[list(columns)]
        return self

    def remove_punctuation(self) -> Self:
        prunctuation = string.punctuation
        self._clean_data['Text'] = self._clean_data['Text'].str.translate(str.maketrans(' ', ' ', prunctuation))
        return self

    def convert_to_lowercase(self) -> Self:
        self._clean_data['Text'] = self._clean_data['Text'].str.lower()
        return self

    def remove_unclassified_tweets(self) -> Self:
        self._clean_data = self._clean_data[self._clean_data['Biased'].notna()]
        return self

    @property
    def clean_data(self):
        return self._clean_data