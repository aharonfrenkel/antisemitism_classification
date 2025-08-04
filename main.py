from src import DataLoader, ReportBuilder


def main():
    data = DataLoader.load_csv(r'C:\Users\User\Desktop\exec_project\data\tweets_dataset.csv')
    report = ReportBuilder(data)
    report.export_clean_data()
    report.export_data_analysis()


if __name__ == '__main__':
    main()