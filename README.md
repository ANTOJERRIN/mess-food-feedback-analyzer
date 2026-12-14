## Problem Statement
Mess food quality varies daily, and students often face inconsistency in food quality, cleanliness, and taste.

## Objective
To analyze and predict mess food ratings using machine learning based on different factors.

## Features Used
- Food Quality
- Cleanliness
- Quantity
- Taste

## Model Used
Linear Regression

## Run locally

From the repository root, install the dependencies and start Django.

    python -m pip install -r requirements.txt
    python app.py runserver

Open http://127.0.0.1:8000/ and enter the four scores to see an estimated rating.
This development app fits the model from the bundled CSV and does not load a serialized model.

Run `python model/train_model.py` to print deterministic holdout R-squared and
`python analysis.py` to see the feedback chart. Run `python app.py test mess_feedback`
to check the prediction form.
