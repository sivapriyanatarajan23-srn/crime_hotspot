from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

def prepare_features(df):
    features = ['Latitude', 'Longitude', 'Crime_Type', 'Crime_Count', 'Hour']
    X = df[features]
    y = df['High_Risk']
    return X, y

def train_model(X, y, test_size, random_state, max_depth):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    model = DecisionTreeClassifier(max_depth=max_depth)
    model.fit(X_train, y_train)

    return model, X_test, y_test