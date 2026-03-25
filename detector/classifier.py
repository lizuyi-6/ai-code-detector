"""ML-based code classifier using TF-IDF + Logistic Regression."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class CodeClassifier:
    """Machine learning classifier for AI-generated code detection."""

    def __init__(self):
        self.model = None
        self.vectorizer = None
        self._pipeline = None
        self._trained = False

    def train(self, X_train: list, y_train: list):
        """
        Train TF-IDF + Logistic Regression model.
        X_train: list of code strings
        y_train: list of labels (1 = AI, 0 = human)
        """
        texts = [self.extract_features_for_ml(code) for code in X_train]

        self._pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=3000,
                ngram_range=(1, 3),
                sublinear_tf=True,
            )),
            ('clf', LogisticRegression(
                max_iter=500,
                class_weight='balanced',
                random_state=42,
            )),
        ])

        self._pipeline.fit(texts, y_train)
        self._trained = True

    def predict_proba(self, features: dict) -> float:
        """
        Predict AI probability. Falls back to 50 if not trained.
        Returns 0-100.
        """
        if not self._trained or not isinstance(features, dict):
            return 50.0
        code = features.get('_raw_code', '')
        if not code:
            return 50.0
        text = self.extract_features_for_ml(code)
        proba = self._pipeline.predict_proba([text])[0]
        # proba[1] = probability of AI (class 1)
        return round(proba[1] * 100, 1)

    def extract_features_for_ml(self, code: str) -> str:
        """
        Convert code into a flat text representation for TF-IDF.
        Strips comments, normalizes whitespace, and concatenates tokens.
        """
        # Remove line comments
        code = re.sub(r'//.*', ' ', code)
        code = re.sub(r'#.*', ' ', code)
        # Remove block comments
        code = re.sub(r'/\*.*?\*/', ' ', code, flags=re.DOTALL)
        # Remove docstrings
        code = re.sub(r'""".*?"""', ' ', code, flags=re.DOTALL)
        code = re.sub(r"'''.*?'''", ' ', code, flags=re.DOTALL)
        # Normalize whitespace
        code = re.sub(r'\s+', ' ', code).strip()
        return code
