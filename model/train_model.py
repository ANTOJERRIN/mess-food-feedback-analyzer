from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

if __package__:
    from .ratings import fitted_model, load_samples
else:
    from ratings import fitted_model, load_samples


def main():
    inputs, ratings = load_samples()
    train_x, test_x, train_y, test_y = train_test_split(
        inputs, ratings, test_size=0.2, random_state=42
    )
    evaluation_model = LinearRegression().fit(train_x, train_y)
    print(f"Holdout R-squared: {evaluation_model.score(test_x, test_y):.3f}")
    fitted_model()
    print(f"Prediction model fitted on {len(ratings)} ratings.")


if __name__ == "__main__":
    main()
