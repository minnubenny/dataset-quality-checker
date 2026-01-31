def analyze_duplicates(df):
    duplicate_count = df.duplicated().sum()
    duplicate_percent = (duplicate_count / len(df)) * 100
    return duplicate_count, duplicate_percent

