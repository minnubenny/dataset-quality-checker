def analyze_class_imbalance(df, label_column):
    class_counts = df[label_column].value_counts()
    imbalance_ratio = class_counts.max() / class_counts.min()
    return class_counts, imbalance_ratio

