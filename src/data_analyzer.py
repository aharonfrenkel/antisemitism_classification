from typing import Dict, Any

import pandas as pd


class DataAnalyzer:
    def __init__(self, data: pd.DataFrame) -> None:
        self._data = data

    def count_tweets(self) -> Dict[str, int]:
        total_tweets = len(self._data)
        category_counts = self._data['Biased'].value_counts().to_dict()

        result = {
            'total': total_tweets,
            'antisemite': category_counts.get(1, 0),
            'not_antisemite': category_counts.get(0, 0),
            'undefined': category_counts.get('NaN', 0)
        }

        return result

    def avg_len_tweets(self) -> Dict[str, int]:
        self._data['len_words_tweets'] = self._data['Text'].str.split().str.len()
        total_avg = self._data['len_words_tweets'].mean()
        category_avg = self._data.groupby('Biased')['len_words_tweets'].mean().to_dict()

        result = {
            'total': total_avg,
            'antisemite': category_avg.get(1, 0),
            'not_antisemite': category_avg.get(0, 0)
        }

        return result

    def longest_tweets(self, count: int = 3) -> Dict[str, list]:
        antisemite = self._data[self._data['Biased'] == 1]['Text'].str.len().sort_values(ascending=False).head(count)
        not_antisemite = self._data[self._data['Biased'] == 0]['Text'].str.len().sort_values(ascending=False).head(count)
        result = {
            'antisemite': antisemite.tolist(),
            'not_antisemite': not_antisemite.tolist()
        }
        return result

    def most_common_words(self, count: int = 10) -> Dict[str, int]:
        words = self._data['Text'].str.split().explode().value_counts(ascending=False).head(count)

        result = {
            'total': words.index.tolist()
        }

        return result

    def count_uppercase_words(self) -> Dict[str, int]:
        total = self._data['Text'].str.split().explode().str.isupper().sum()
        antisemite = self._data[self._data['Biased'] == 1]['Text'].str.split().explode().str.isupper().sum()
        not_antisemite = self._data[self._data['Biased'] == 0]['Text'].str.split().explode().str.isupper().sum()
        result = {
            'total': int(total),
            'antisemite': int(antisemite),
            'not_antisemite': int(not_antisemite)
        }
        return result

    def get_all_analysis(self) -> Dict[str, Any]:
        result = {
            'total_tweets': self.count_tweets(),
            'average_length': self.avg_len_tweets(),
            'longest_3_tweets': self.longest_tweets(),
            'common_words': self.most_common_words(),
            'uppercase_words': self.count_uppercase_words()
        }
        return result