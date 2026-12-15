# Evaluating a House Price Model

A model learns to predict house prices from features such as floor area, location, and building age.

We set aside some houses before training. Their sale prices help us check how well the model predicts prices for houses it has not seen before.

Low training error and much higher error on unseen data can be a sign of overfitting. The model may have learned patterns that are specific to the training examples.
