# CELL 1: Clean column names

def clean_column_names(df):
    df.columns = df.columns.str.strip()
    return df

# CELL 2: Drop unwanted columns

def clean_data(df):
    return df.drop(columns=["X", "Y"], errors="ignore")

# CELL 3: Encode target

from sklearn.preprocessing import LabelEncoder

def encode_target(df):
    le = LabelEncoder()
    df["SUSCEP"] = le.fit_transform(df["SUSCEP"])
    return df, le

# CELL 4: Split data

from sklearn.model_selection import train_test_split

def split_data(df):
    X = df.drop("SUSCEP", axis=1)
    y = df["SUSCEP"]

    return train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

