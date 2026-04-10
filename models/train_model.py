import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, IsolationForest

def train_model(df):
    X = df[['amount', 'hour']]
    y = df['is_fraud']

    X_train, X_test, y_train, y_test = train_test_split(X, y)

    # Supervised
    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    # Unsupervised
    iso = IsolationForest(contamination=0.1)
    iso.fit(X)

    joblib.dump(model, "models/supervised.pkl")
    joblib.dump(iso, "models/unsupervised.pkl")