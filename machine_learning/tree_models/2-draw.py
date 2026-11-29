#!/usr/bin/env python3
"""Display the decision rules of a trained decision tree."""

from sklearn import tree


def draw(clf, feature_names, class_names):
    """Print the textual representation of a trained decision tree."""
    print(tree.export_text(
        clf,
        feature_names=list(feature_names),
        class_names=list(class_names)
    ))
