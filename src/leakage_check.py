from sklearn.model_selection import train_test_split

def check_data_leakage(df, label_column):
    X = df.drop(columns=[label_column])
    y = df[label_column]

    X_train, X_test, _, _ = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    overlap = X_train.merge(X_test, how="inner")
    return len(overlap) > 0

