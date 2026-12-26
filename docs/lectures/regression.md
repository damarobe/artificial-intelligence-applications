# 06. Regression

*Artificial Intelligence Applications — Lecture 6*

![Title slide](../assets/slides/regression/slide-001.webp)

## Overview

Linear, polynomial, multiple, logistic, support-vector and kernel regression. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Linear regression** in the context of regression.
- Explain or apply **Gradient descent** in the context of regression.
- Explain or apply **Loss functions** in the context of regression.
- Explain or apply **Regression metrics** in the context of regression.

## Key concepts and cross-references

- [Linear regression](../concepts/linear-regression.md)
- [Gradient descent](../concepts/gradient-descent.md)
- [Loss functions](../concepts/loss-functions.md)
- [Regression metrics](../concepts/regression-metrics.md)

## Related lectures

- [Lecture 1: Decision Trees](decision-trees.md)
- [Lecture 5: Time Series Prediction](time-series-prediction.md)
- [Lecture 7: Artificial Neural Networks](neural-networks.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Regression

A lightweight, hands-on tutorial on regression for students: fitting lines, squared and absolute errors, gradient descent, multiple and polynomial regression, overfitting, logistic regression and residual plots, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/regression/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/regression.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/regression/index.html" title="Preview of Regression interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Backpropagation**](../animations/backpropagation.md) — Follow how errors propagate backward through a network to update its weights. *(Related film; primary placement: Lecture 7.)*
- [**How to Train an AI Model**](../animations/model-training.md) — Review the model-development loop: data preparation, training, loss and evaluation. *(Related film; primary placement: Lecture 3.)*
- [**Inside a Neural Network**](../animations/inside-neural-network.md) — Look inside layers of weighted connections and see how a network learns. *(Related film; primary placement: Lecture 7.)*
- [**Loss Functions in Neural Networks**](../animations/loss-functions.md) — Discover how loss functions turn prediction errors into learning signals. 
- [**Overfitting: When AI Memorizes**](../animations/overfitting.md) — Visualize the difference between learning a pattern and memorizing training examples. *(Related film; primary placement: Lecture 1.)*
- [**Supervised Learning**](../animations/supervised-learning.md) — Introduce learning from labeled input–output examples. *(Related film; primary placement: Lecture 1.)*

<a class="md-button md-button--primary" href="../../animations/apps/loss-functions/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Loss Functions in Neural Networks ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/loss-functions/index.html" title="Loss Functions in Neural Networks: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Regression laboratory" src="../../interactive/regression/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/regression/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**75 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Contents {#slide-2}

[![Lecture 6, slide 2](../assets/slides/regression/slide-002.webp)](../assets/slides/regression/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    Contents
    • Problem and Definitions of Regression
    • Linear Regression
    • Loss function and gradient descent
    • Polynomial Regression
    • Multiple regression
    • Logistic regression
    • Support Vector Regression
    • Kernel Regression
    • Performance evaluation metrics
    • Applications


### Slide 3: Slide 3 {#slide-3}

[![Lecture 6, slide 3](../assets/slides/regression/slide-003.webp)](../assets/slides/regression/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Slide 4 {#slide-4}

[![Lecture 6, slide 4](../assets/slides/regression/slide-004.webp)](../assets/slides/regression/slide-004.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 5: Regression vs {#slide-5}

[![Lecture 6, slide 5](../assets/slides/regression/slide-005.webp)](../assets/slides/regression/slide-005.webp)

??? note "Extracted slide text (slide 5)"

    Regression vs
    Classification
    Both are supervised learning!
    Nature of Output
    • Regression: results in quantitative values
    • Classification: results in qualitative labels.
    Problem:
    • Regression: predict a value along a continuum,
    • Classification: separate data points into predefined categories
    Evaluation
    • Regression: difference between the predicted and actual numerical values
    • Classification: accuracy of class assignment


### Slide 6: Types of Regression in Machine Learning {#slide-6}

[![Lecture 6, slide 6](../assets/slides/regression/slide-006.webp)](../assets/slides/regression/slide-006.webp)

??? note "Extracted slide text (slide 6)"

    Types of Regression in Machine Learning
    • Linear Regression: Models a linear relationship between the
    dependent and independent variables.
    • Polynomial Regression: Extends linear regression to model
    non-linear relationships.
    • Multiple Regression: Models relationship between one
    dependent variable and multiple independent variables.
    • Logistic Regression: Used for binary classification problems,
    predicting the probability of a categorical outcome.
    • Decision Tree Regression: Uses decisions trees to analyze
    data and predict continuous values by learning simple
    decision rules inferred from the data features.
    • Support Vector Regression: Uses SVM to predict continuous
    values by finding hyperplane that best fits data within a
    tolerance margin.


### Slide 7: Slide 7 {#slide-7}

[![Lecture 6, slide 7](../assets/slides/regression/slide-007.webp)](../assets/slides/regression/slide-007.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 8: Regression Workflow {#slide-8}

[![Lecture 6, slide 8](../assets/slides/regression/slide-008.webp)](../assets/slides/regression/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: Regression {#slide-9}

[![Lecture 6, slide 9](../assets/slides/regression/slide-009.webp)](../assets/slides/regression/slide-009.webp)

??? note "Extracted slide text (slide 9)"

    Regression
    Analysis
    • Defining Variables and Gathering Data
    • Plotting Data
    • Analyzing Correlations
    • Introducing the Regression Line
    • Understanding the Regression Line
    • Interpreting the Formula
    • Considering Error


### Slide 10: Slide 10 {#slide-10}

[![Lecture 6, slide 10](../assets/slides/regression/slide-010.webp)](../assets/slides/regression/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: Slide 11 {#slide-11}

[![Lecture 6, slide 11](../assets/slides/regression/slide-011.webp)](../assets/slides/regression/slide-011.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 12: Slide 12 {#slide-12}

[![Lecture 6, slide 12](../assets/slides/regression/slide-012.webp)](../assets/slides/regression/slide-012.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 13: Main Concepts in Regression {#slide-13}

[![Lecture 6, slide 13](../assets/slides/regression/slide-013.webp)](../assets/slides/regression/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    Main Concepts in Regression
    Dependent (or Target) Variable (Y):
    • the outcome that the regression model aims to predict
    based on given inputs.
    Independent (or Predictor) Variable (X):
    • Influences or determines the value of dependent variable.
    Data Points:
    • Observations from the dataset.
    Line of Regression:
    • Predicted relationship between independent and dependent
    variables.
    Error (Residuals):
    • Difference between actual data points and predicted values.


### Slide 14: Slide 14 {#slide-14}

[![Lecture 6, slide 14](../assets/slides/regression/slide-014.webp)](../assets/slides/regression/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Slide 15 {#slide-15}

[![Lecture 6, slide 15](../assets/slides/regression/slide-015.webp)](../assets/slides/regression/slide-015.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 16: Slide 16 {#slide-16}

[![Lecture 6, slide 16](../assets/slides/regression/slide-016.webp)](../assets/slides/regression/slide-016.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 17: Example: 1D Linear regression model {#slide-17}

[![Lecture 6, slide 17](../assets/slides/regression/slide-017.webp)](../assets/slides/regression/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    Example: 1D Linear regression model
    • Model:
    • Parameters
    y-offset
    slope


### Slide 18: How to read linear regression {#slide-18}

[![Lecture 6, slide 18](../assets/slides/regression/slide-018.webp)](../assets/slides/regression/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    How to read linear regression
    model coefficients?
    • Larger slopes → steeper lines (stronger
    relationships).
    • Positive slopes → increasing trends (as X increases,
    Y increases).
    • Negative slopes → decreasing trends (as X
    increases, Y decreases).
    • Larger intercepts → shift the entire line up or
    down.


### Slide 19: Example: 1D Linear regression training data {#slide-19}

[![Lecture 6, slide 19](../assets/slides/regression/slide-019.webp)](../assets/slides/regression/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Example: 1D Linear regression training data
    “Least squares loss function”


### Slide 20: Example: 1D Linear regression loss function {#slide-20}

[![Lecture 6, slide 20](../assets/slides/regression/slide-020.webp)](../assets/slides/regression/slide-020.webp)


> **🎞️ Related animation:** [Loss Functions in Neural Networks](../animations/loss-functions.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 20)"

    Example: 1D Linear regression loss function
    Loss function:
    “Least squares loss function”


### Slide 21: Example: 1D Linear regression loss function {#slide-21}

[![Lecture 6, slide 21](../assets/slides/regression/slide-021.webp)](../assets/slides/regression/slide-021.webp)

??? note "Extracted slide text (slide 21)"

    Example: 1D Linear regression loss function
    Loss function:
    “Least squares loss function”


### Slide 22: Example: 1D Linear regression loss function {#slide-22}

[![Lecture 6, slide 22](../assets/slides/regression/slide-022.webp)](../assets/slides/regression/slide-022.webp)

??? note "Extracted slide text (slide 22)"

    Example: 1D Linear regression loss function
    Loss function:
    “Least squares loss function”


### Slide 23: Example: 1D Linear regression loss function {#slide-23}

[![Lecture 6, slide 23](../assets/slides/regression/slide-023.webp)](../assets/slides/regression/slide-023.webp)

??? note "Extracted slide text (slide 23)"

    Example: 1D Linear regression loss function


### Slide 24: How to Find Optimal Regression Model {#slide-24}

[![Lecture 6, slide 24](../assets/slides/regression/slide-024.webp)](../assets/slides/regression/slide-024.webp)

??? note "Extracted slide text (slide 24)"

    How to Find Optimal Regression Model?


### Slide 25: Slide 25 {#slide-25}

[![Lecture 6, slide 25](../assets/slides/regression/slide-025.webp)](../assets/slides/regression/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Slide 26 {#slide-26}

[![Lecture 6, slide 26](../assets/slides/regression/slide-026.webp)](../assets/slides/regression/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Slide 27 {#slide-27}

[![Lecture 6, slide 27](../assets/slides/regression/slide-027.webp)](../assets/slides/regression/slide-027.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 28: Gradient Descent {#slide-28}

[![Lecture 6, slide 28](../assets/slides/regression/slide-028.webp)](../assets/slides/regression/slide-028.webp)

??? note "Extracted slide text (slide 28)"

    Gradient Descent
    Algorithm
    • The learning rate alpha controls how
    fast the algorithm updates the values.
    • The gradients adjust m and b to
    reduce the error at each step.
    • The process continues until it
    converges to the minimum error.


### Slide 29: Example: How Gradient Descent Works {#slide-29}

[![Lecture 6, slide 29](../assets/slides/regression/slide-029.webp)](../assets/slides/regression/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    Example: How Gradient Descent Works


### Slide 30: Example: How Gradient Descent Works {#slide-30}

[![Lecture 6, slide 30](../assets/slides/regression/slide-030.webp)](../assets/slides/regression/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    Example: How Gradient Descent Works


### Slide 31: Example: How Gradient Descent Works {#slide-31}

[![Lecture 6, slide 31](../assets/slides/regression/slide-031.webp)](../assets/slides/regression/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    Example: How Gradient Descent Works


### Slide 32: Example: How Gradient Descent Works {#slide-32}

[![Lecture 6, slide 32](../assets/slides/regression/slide-032.webp)](../assets/slides/regression/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Example: How Gradient Descent Works


### Slide 33: Example: How Gradient Descent Works {#slide-33}

[![Lecture 6, slide 33](../assets/slides/regression/slide-033.webp)](../assets/slides/regression/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Example: How Gradient Descent Works
    This technique is known as gradient descent


### Slide 34: Slide 34 {#slide-34}

[![Lecture 6, slide 34](../assets/slides/regression/slide-034.webp)](../assets/slides/regression/slide-034.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 35: Slide 35 {#slide-35}

[![Lecture 6, slide 35](../assets/slides/regression/slide-035.webp)](../assets/slides/regression/slide-035.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 36: 1D Linear regression testing {#slide-36}

[![Lecture 6, slide 36](../assets/slides/regression/slide-036.webp)](../assets/slides/regression/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    1D Linear regression testing
    • Test with different set of paired input/output data
    • Measure performance
    • Degree to which this is same as training = generalization
    • Might not generalize well because
    • Model too simple
    • Model too complex
    • fits to statistical peculiarities of data
    • this is known as overfitting


### Slide 37: Example in Python {#slide-37}

[![Lecture 6, slide 37](../assets/slides/regression/slide-037.webp)](../assets/slides/regression/slide-037.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 38: Slide 38 {#slide-38}

[![Lecture 6, slide 38](../assets/slides/regression/slide-038.webp)](../assets/slides/regression/slide-038.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 39: Polynomial Regression vs. Linear Regression {#slide-39}

[![Lecture 6, slide 39](../assets/slides/regression/slide-039.webp)](../assets/slides/regression/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    Polynomial Regression vs. Linear Regression
    Polynomial Regression extends linear regression by fitting a
    higher-degree relationship:
    When to Use Each Model
    • Use Linear Regression when the data follows a straight-line
    trend.
    • Use Polynomial Regression when the data shows non-
    linearity and requires a curved function for better accuracy.
    Risk of Overfitting
    • Linear regression has a lower risk of overfitting since it
    assumes a simple relationship.
    • Polynomial regression can overfit the data if the degree of
    the polynomial is too high.


### Slide 40: Slide 40 {#slide-40}

[![Lecture 6, slide 40](../assets/slides/regression/slide-040.webp)](../assets/slides/regression/slide-040.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 41: Polynomial {#slide-41}

[![Lecture 6, slide 41](../assets/slides/regression/slide-041.webp)](../assets/slides/regression/slide-041.webp)

??? note "Extracted slide text (slide 41)"

    Polynomial
    Regression in
    Python


### Slide 42: Slide 42 {#slide-42}

[![Lecture 6, slide 42](../assets/slides/regression/slide-042.webp)](../assets/slides/regression/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Slide 43 {#slide-43}

[![Lecture 6, slide 43](../assets/slides/regression/slide-043.webp)](../assets/slides/regression/slide-043.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 44: Slide 44 {#slide-44}

[![Lecture 6, slide 44](../assets/slides/regression/slide-044.webp)](../assets/slides/regression/slide-044.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 45: Multiple Regression Model {#slide-45}

[![Lecture 6, slide 45](../assets/slides/regression/slide-045.webp)](../assets/slides/regression/slide-045.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 46: When linear regression fails Example problem {#slide-46}

[![Lecture 6, slide 46](../assets/slides/regression/slide-046.webp)](../assets/slides/regression/slide-046.webp)

??? note "Extracted slide text (slide 46)"

    When linear regression fails? Example problem
    Problem: Continuous Predictions for Discrete
    Outcomes
    • Linear Regression assumes that the output
    (dependent variable) is continuous, but
    many problems involve binary (0/1) or
    categorical outcomes.
    Binary Classification Problem
    • Linear Regression can predict values outside
    the range [0,1], making the results
    meaningless.


### Slide 47: How to perform regression on binary {#slide-47}

[![Lecture 6, slide 47](../assets/slides/regression/slide-047.webp)](../assets/slides/regression/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    How to perform regression on binary
    outcomes?
    • When dealing with binary outcomes (i.e., two possible
    categories like "Yes/No"), standard Linear Regression is not
    suitable.
    • Why Not Use Linear Regression for Binary Outcomes?
    • Linear Regression predicts continuous values, which can fall
    outside the 0–1 probability range.
    • The relationship between independent variables and binary
    outcomes is often non-linear, making a simple straight-line
    fit inappropriate.


### Slide 48: Slide 48 {#slide-48}

[![Lecture 6, slide 48](../assets/slides/regression/slide-048.webp)](../assets/slides/regression/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Logistic Regression {#slide-49}

[![Lecture 6, slide 49](../assets/slides/regression/slide-049.webp)](../assets/slides/regression/slide-049.webp)

??? note "Extracted slide text (slide 49)"

    Logistic Regression
    What is Logistic Regression?
    • A classification algorithm used for binary (0/1) and multi-class
    classification problems.
    • Estimates the probability that a given input belongs to a particular
    category.
    • Uses the sigmoid function (S-Curve) to map predictions into a
    probability range between 0 and 1.
    How Does Logistic Regression Work?
    • Instead of fitting a straight line (as in Linear Regression), it fits an S-
    shaped (sigmoid) curve.
    • The model predicts probabilities, and a decision threshold (usually 0.5)
    is used to classify data points.
    • If probability > 0.5, classify as 1 (positive class), otherwise classify as 0
    (negative class).


### Slide 50: Logistic Regression {#slide-50}

[![Lecture 6, slide 50](../assets/slides/regression/slide-050.webp)](../assets/slides/regression/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    Logistic Regression
    1. Output Variable:
    1. Linear Regression: dependent variable is continuous
    2. Logistic Regression: dependent variable is categorical. The outputs are
    probabilities that a given input point belongs to a certain class.
    2. Assumptions:
    1. Linear Regression: there is a linear relationship between the
    independent variables and the dependent variable.
    2. Logistic Regression: Does not assume a linear relationship between the
    independent variables and the dependent variable.
    3. Estimation Method:
    1. Linear Regression: using Ordinary Least Squares (OLS), which minimizes
    the sum of squared residuals.
    2. Logistic Regression: using Maximum Likelihood Estimation (MLE), which
    finds parameter values that maximize likelihood of observed sample.
    4. Interpretation of Coefficients:
    1. Linear Regression: Coefficients represent the change in the dependent
    variable for a one-unit change in the predictor.
    2. Logistic Regression: Coefficients represent the change in the log-odds for
    a one-unit change in the predictor.


### Slide 51: Logistic Regression: Example in Python {#slide-51}

[![Lecture 6, slide 51](../assets/slides/regression/slide-051.webp)](../assets/slides/regression/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    Logistic Regression: Example in Python


### Slide 52: Slide 52 {#slide-52}

[![Lecture 6, slide 52](../assets/slides/regression/slide-052.webp)](../assets/slides/regression/slide-052.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 53: Creating a {#slide-53}

[![Lecture 6, slide 53](../assets/slides/regression/slide-053.webp)](../assets/slides/regression/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: Regression Trees: Example {#slide-54}

[![Lecture 6, slide 54](../assets/slides/regression/slide-054.webp)](../assets/slides/regression/slide-054.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 55: Regression Tree: Example in Python {#slide-55}

[![Lecture 6, slide 55](../assets/slides/regression/slide-055.webp)](../assets/slides/regression/slide-055.webp)

??? note "Extracted slide text (slide 55)"

    Regression Tree: Example in Python


### Slide 56: Slide 56 {#slide-56}

[![Lecture 6, slide 56](../assets/slides/regression/slide-056.webp)](../assets/slides/regression/slide-056.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 57: Slide 57 {#slide-57}

[![Lecture 6, slide 57](../assets/slides/regression/slide-057.webp)](../assets/slides/regression/slide-057.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 58: Slide 58 {#slide-58}

[![Lecture 6, slide 58](../assets/slides/regression/slide-058.webp)](../assets/slides/regression/slide-058.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 59: Ridge Regression {#slide-59}

[![Lecture 6, slide 59](../assets/slides/regression/slide-059.webp)](../assets/slides/regression/slide-059.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 60: Support Vector Regression {#slide-60}

[![Lecture 6, slide 60](../assets/slides/regression/slide-060.webp)](../assets/slides/regression/slide-060.webp)

??? note "Extracted slide text (slide 60)"

    Support Vector Regression
    • Definition: regression model that uses Support Vectors
    to predict continuous values.
    • Hyperplane: finds an optimal hyperplane that best fits
    the data while keeping most data points within a certain
    margin (epsilon-insensitive zone).
    • Decision Boundaries: creates two parallel decision
    boundaries around the hyperplane, within which
    predictions are not penalized.
    • Epsilon-insensitive Loss Function: ignores errors
    that are within a defined threshold (epsilon). Only errors
    that exceed threshold contribute to model training.
    • Support Vectors: considers data points that are
    outside the epsilon margin as support vectors.


### Slide 61: Slide 61 {#slide-61}

[![Lecture 6, slide 61](../assets/slides/regression/slide-061.webp)](../assets/slides/regression/slide-061.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 62: SVR: Example in Python {#slide-62}

[![Lecture 6, slide 62](../assets/slides/regression/slide-062.webp)](../assets/slides/regression/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Slide 63 {#slide-63}

[![Lecture 6, slide 63](../assets/slides/regression/slide-063.webp)](../assets/slides/regression/slide-063.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 64: Slide 64 {#slide-64}

[![Lecture 6, slide 64](../assets/slides/regression/slide-064.webp)](../assets/slides/regression/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Kernel Regression: Example in Python {#slide-65}

[![Lecture 6, slide 65](../assets/slides/regression/slide-065.webp)](../assets/slides/regression/slide-065.webp)

??? note "Extracted slide text (slide 65)"

    Kernel Regression: Example in Python


### Slide 66: Slide 66 {#slide-66}

[![Lecture 6, slide 66](../assets/slides/regression/slide-066.webp)](../assets/slides/regression/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Slide 67 {#slide-67}

[![Lecture 6, slide 67](../assets/slides/regression/slide-067.webp)](../assets/slides/regression/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 68: Slide 68 {#slide-68}

[![Lecture 6, slide 68](../assets/slides/regression/slide-068.webp)](../assets/slides/regression/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 69: Performance Evaluation in Python {#slide-69}

[![Lecture 6, slide 69](../assets/slides/regression/slide-069.webp)](../assets/slides/regression/slide-069.webp)

??? note "Extracted slide text (slide 69)"

    Performance Evaluation in Python
    • R-squared
    • MAE
    • RMSE


### Slide 70: R-squared {#slide-70}

[![Lecture 6, slide 70](../assets/slides/regression/slide-070.webp)](../assets/slides/regression/slide-070.webp)

??? note "Extracted slide text (slide 70)"

    R-squared
    (Coefficient of Determination)
    • Statistical measure of regression model
    • R-squared values ​range from 0 to 1, or expressed
    as a percentage from 0% to 100%.
    • The higher the model’s R-Squared value, the
    better the regression line fits the data.
    • Usually, a good model should have an R-squared
    greater than 0.8.
    • R-squared values ​very close to 1 are likely
    overfitting of the model and should be avoided.


### Slide 71: Slide 71 {#slide-71}

[![Lecture 6, slide 71](../assets/slides/regression/slide-071.webp)](../assets/slides/regression/slide-071.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 72: Slide 72 {#slide-72}

[![Lecture 6, slide 72](../assets/slides/regression/slide-072.webp)](../assets/slides/regression/slide-072.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 73: When to Use Regression {#slide-73}

[![Lecture 6, slide 73](../assets/slides/regression/slide-073.webp)](../assets/slides/regression/slide-073.webp)

??? note "Extracted slide text (slide 73)"

    When to Use Regression?
    Prediction and Forecasting:
    • Fundamental tools for predicting continuous variables.
    Data Understanding:
    • Understanding the relationships between variables.
    Evaluating Trends and Patterns:
    • Identifying and quantifying trends and patterns in datasets
    Feature Importance:
    • Provide insights into the importance of different features
    Algorithm Development:
    • Many AI algorithms, including neural networks, can be
    viewed as extensions of regression.
    Decision Making:
    • Can be employed or help to make decisions


### Slide 74: Slide 74 {#slide-74}

[![Lecture 6, slide 74](../assets/slides/regression/slide-074.webp)](../assets/slides/regression/slide-074.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 75: Questions {#slide-75}

[![Lecture 6, slide 75](../assets/slides/regression/slide-075.webp)](../assets/slides/regression/slide-075.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

