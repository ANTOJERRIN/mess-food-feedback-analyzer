from csv import DictReader
from functools import lru_cache
from pathlib import Path

from sklearn.linear_model import LinearRegression


FEATURES = ("food_quality", "cleanliness", "quantity", "taste")
DATASET = Path(__file__).resolve().parents[1] / "data" / "mess_data.csv"


def load_samples():
    with DATASET.open(encoding="utf-8-sig", newline="") as handle:
        samples = list(DictReader(handle))
    inputs = [[int(sample[feature]) for feature in FEATURES] for sample in samples]
    return inputs, [int(sample["rating"]) for sample in samples]


@lru_cache(maxsize=1)
def fitted_model():
    inputs, ratings = load_samples()
    return LinearRegression().fit(inputs, ratings)


def predict_rating(scores):
    predicted = fitted_model().predict([[scores[feature] for feature in FEATURES]])[0]
    return min(5.0, max(1.0, float(predicted)))
