import json
from pathlib import Path

import pandas as pd

from src.data_analyzer import DataAnalyzer
from src.text_cleaner import TextCleaner


results_path = Path(__file__).parent.parent / 'results'

class ReportBuilder:
    def __init__(self, data: pd.DataFrame) -> None:
        self._data = data

    def export_clean_data(self) -> None:
        cleaner = (TextCleaner(self._data)
                   .remove_unclassified_tweets()
                   .retrieve_relevant_columns()
                   .remove_punctuation()
                   .convert_to_lowercase())
        cleaner.clean_data.to_csv(results_path / 'cleaned_dataset_tweets.csv', index=False)

    def export_data_analysis(self) -> None:
        analyzer = DataAnalyzer(self._data)
        with open(results_path / 'results.json', 'w') as f:
            json.dump(analyzer.get_all_analysis(), f)
        # json.dump(analyzer.get_all_analysis(), open(rf'{results_path}/results.json', 'w'))