#!/usr/bin/env python3
"""Generate predictions using a trained tree-based classifier."""


def generate_predictions(clf, X):
    """Return the predicted class labels for the input samples."""
    return clf.predict(X)
