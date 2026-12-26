# 03. Feature Engineering

*Artificial Intelligence Applications — Lecture 3*

![Title slide](../assets/slides/feature-engineering/slide-001.webp)

## Overview

Feature extraction, selection, ranking, and dimensionality. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Feature selection** in the context of feature engineering.
- Explain or apply **Feature extraction** in the context of feature engineering.
- Explain or apply **Dimensionality** in the context of feature engineering.
- Explain or apply **Feature importance** in the context of feature engineering.

## Key concepts and cross-references

- [Feature selection](../concepts/feature-selection.md)
- [Feature extraction](../concepts/feature-extraction.md)
- [Dimensionality](../concepts/dimensionality.md)
- [Feature importance](../concepts/feature-importance.md)

## Related lectures

- [Lecture 1: Decision Trees](decision-trees.md)
- [Lecture 4: Clustering](clustering.md)
- [Lecture 11: AI Explainability](explainability.md)

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Clustering**](../animations/clustering.md) — See how unlabeled points can be organized into groups based on similarity. *(Related film; primary placement: Lecture 4.)*
- [**Explainable AI: Why Did the AI Decide That?**](../animations/explainable-ai.md) — See how model decisions can be interpreted and scrutinized. *(Related film; primary placement: Lecture 11.)*
- [**How to Train an AI Model**](../animations/model-training.md) — Review the model-development loop: data preparation, training, loss and evaluation. 
- [**Machine Learning vs Deep Learning**](../animations/ml-vs-dl.md) — Compare conventional feature-driven machine learning and deep representation learning. *(Related film; primary placement: Lecture 7.)*
- [**Supervised Learning**](../animations/supervised-learning.md) — Introduce learning from labeled input–output examples. *(Related film; primary placement: Lecture 1.)*
- [**Unsupervised Learning**](../animations/unsupervised-learning.md) — Examine how models discover patterns without labeled training targets. *(Related film; primary placement: Lecture 4.)*

<a class="md-button md-button--primary" href="../../animations/apps/model-training/index.html" target="_blank" rel="noopener">▶ Watch featured animation: How to Train an AI Model ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/model-training/index.html" title="How to Train an AI Model: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Feature Engineering laboratory" src="../../interactive/features/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/features/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**67 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Contents {#slide-2}

[![Lecture 3, slide 2](../assets/slides/feature-engineering/slide-002.webp)](../assets/slides/feature-engineering/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    Contents
    • Definition and role of in machine learning and AI
    • Features and their handling
    • Feature Extraction
    • Feature Selection
    • Filter Methods
    • Wrapper Methods
    • Embedded Methods
    • Hybrid Methods
    • Feature Ranking
    • Feature Explainability


### Slide 3: Slide 3 {#slide-3}

[![Lecture 3, slide 3](../assets/slides/feature-engineering/slide-003.webp)](../assets/slides/feature-engineering/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Slide 4 {#slide-4}

[![Lecture 3, slide 4](../assets/slides/feature-engineering/slide-004.webp)](../assets/slides/feature-engineering/slide-004.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 5: Slide 5 {#slide-5}

[![Lecture 3, slide 5](../assets/slides/feature-engineering/slide-005.webp)](../assets/slides/feature-engineering/slide-005.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 6: PROBLEM {#slide-6}

[![Lecture 3, slide 6](../assets/slides/feature-engineering/slide-006.webp)](../assets/slides/feature-engineering/slide-006.webp)


> **🎞️ Related animation:** [How to Train an AI Model](../animations/model-training.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 6)"

    PROBLEM
    Efficient model training requires feature set reduction
    “Curse of Dimensionality”: too many features for modeling tools to find the
    optimal model
    Computational Complexity: large number of features require more
    computational resources and time to train
    Memory Limitations: Feature set may not fit into memory (for big datasets,
    streaming features)
    Irrelevance/Redundancy: many features may be irrelevant or redundant


### Slide 7: FEATURE ENGINEERING {#slide-7}

[![Lecture 3, slide 7](../assets/slides/feature-engineering/slide-007.webp)](../assets/slides/feature-engineering/slide-007.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 8: Slide 8 {#slide-8}

[![Lecture 3, slide 8](../assets/slides/feature-engineering/slide-008.webp)](../assets/slides/feature-engineering/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: What is feature selection {#slide-9}

[![Lecture 3, slide 9](../assets/slides/feature-engineering/slide-009.webp)](../assets/slides/feature-engineering/slide-009.webp)

??? note "Extracted slide text (slide 9)"

    What is feature selection?
    • Reducing feature space by throwing out
    some of the features
    • Try to find a simple model
    – Occam’s razor: simplest explanation that
    accounts for the data is best
    • Benefits
    – Removed features act as a noise for
    which ML model can perform poorly.
    – Make the ML model results easier to
    understand and debug
    – Could enhance performance of the ML
    model
    – Make model training and inference faster


### Slide 10: TYPES OF FEATURES {#slide-10}

[![Lecture 3, slide 10](../assets/slides/feature-engineering/slide-010.webp)](../assets/slides/feature-engineering/slide-010.webp)

??? note "Extracted slide text (slide 10)"

    TYPES OF FEATURES
    Four types of features:
    Strongly relevant – cannot be removed without affecting original
    value distribution, necessary for optimal model
    Weakly relevant, but not redundant – may or may not be
    necessary for optimal model
    Irrelevant – not necessary to include, do not affect original
    conditional target distribution
    Redundant – can be completely replaced with other features
    Goal of Feature Selection: keep only strongly and (if
    needed) weakly relevant features, remove all the rest


### Slide 11: Extraction vs. Selection {#slide-11}

[![Lecture 3, slide 11](../assets/slides/feature-engineering/slide-011.webp)](../assets/slides/feature-engineering/slide-011.webp)

??? note "Extracted slide text (slide 11)"

    Extraction vs. Selection
    Feature Extraction: finds a Feature Selection: chooses
    set of new features (i.e., a subset of original features.
    through some mapping) from ▪ Physically remove some
    the existing features. features from the feature set.
    ▪Unsupervised Learning Approach
    The mapping f()  x1   x1  could be linear or     x 2 x2    non-linear   xi1   y1   .     .    x   y 2    i2    . .   f ( x )     x = ⎯⎯⎯→ y =  .  x = → y = .    .    .  
    .        .   .  .        y K    x .    iK  .       x N  K<<N K<<N   x N 
    Tends to create brand new ones (combination of the
    original features) and does not use the original features 11


### Slide 12: Irrelevant Features {#slide-12}

[![Lecture 3, slide 12](../assets/slides/feature-engineering/slide-012.webp)](../assets/slides/feature-engineering/slide-012.webp)

??? note "Extracted slide text (slide 12)"

    Irrelevant Features
    ◼ Feature selection focuses on removing non-informative or redundant features (predictors).
    ◼ Irrelevant data: any data that does not contribute to solution:
    ◼ E.g.,: noise, outliers, duplicates, errors, or random values
    ◼ Do not use features where:
    ❖Almost all instances have the same value (no information)
    ❖Almost all instances have unique values (SSN, phone-numbers)
    ◼Might be able to use a variation of the feature (such as area code)
    ❖A feature is highly correlated with another feature
    ◼a feature may be redundant and only one is needed
    ❖Careful if a feature is too highly correlated (multicollinear) with the target variable (class)
    ◼Feature may just be a synonym with the target and lead to overfitting


### Slide 13: How to identify irrelevant features in dataset {#slide-13}

[![Lecture 3, slide 13](../assets/slides/feature-engineering/slide-013.webp)](../assets/slides/feature-engineering/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    How to identify irrelevant features in dataset?
    Check for Constant or Low-Variance Features
    • Features where almost all instances have the same value.
    • Example: A column with 99% of values being the same contributes no useful information.
    Detect Unique or ID-Like Features
    • Features with mostly unique values (e.g., Social Security No, phone number, customer ID).
    • Such features do not provide generalizable patterns for machine learning models.
    Analyze Correlation with the Target Variable
    • Use statistical methods (e.g., Pearson correlation, Mutual Information).
    • If a feature has almost no correlation with the target variable, it is likely irrelevant.
    Check for Redundant Features Using Correlation Matrix
    • Highly correlated features may contain redundant information.
    • Keep only one feature among strongly correlated pairs to avoid multicollinearity.
    3/2/2026 13


### Slide 14: Slide 14 {#slide-14}

[![Lecture 3, slide 14](../assets/slides/feature-engineering/slide-014.webp)](../assets/slides/feature-engineering/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Zero-Variance Features {#slide-15}

[![Lecture 3, slide 15](../assets/slides/feature-engineering/slide-015.webp)](../assets/slides/feature-engineering/slide-015.webp)

??? note "Extracted slide text (slide 15)"

    Zero-Variance Features
    ◼A Feature (predictor) only takes 1 value (= constant predictor).
    ◼Contains no information as there isn’t a relationship between target and predictor
    ◼Example in Python
    from sklearn.compose import ColumnTransformer
    from sklearn.feature_selection import VarianceThreshold
    from sklearn.compose import make_column_selector
    import numpy as np
    ct = ColumnTransformer( [('onehot’,
    VarianceThreshold(threshold=0),
    make_column_selector(dtype_include=np.number))],
    remainder="passthrough")
    ct.fit(…)


### Slide 16: Not-Available (Missing) Features {#slide-16}

[![Lecture 3, slide 16](../assets/slides/feature-engineering/slide-016.webp)](../assets/slides/feature-engineering/slide-016.webp)

??? note "Extracted slide text (slide 16)"

    Not-Available (Missing) Features
    ◼Remove or
    ◼Simple imputation: missing values for some variable replaced by single value
    ◼Constant value
    ◼Mean value
    ◼Python Example:
    from sklearn.compose import ColumnTransformer
    from sklearn.impute import SimpleImputer
    ct = ColumnTransformer( [('mean_impute’,
    SimpleImputer(strategy='mean'), [ <List of Features> ])],
    remainder="passthrough")
    ct.fit(…)


### Slide 17: Not-Available (Missing) Features {#slide-17}

[![Lecture 3, slide 17](../assets/slides/feature-engineering/slide-017.webp)](../assets/slides/feature-engineering/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    Not-Available (Missing) Features
    ◼Model Based Imputation: predict using other features (variables)
    ◼Linear Regression
    ◼K-Nearest Neighbor (KNN)
    ◼Python Example:
    from sklearn.compose import ColumnTransformer
    from sklearn.impute import KNNImputer
    ct = ColumnTransformer( [('na_indicator', KNNImputer(),
    [ <list of features> ])],
    remainder="passthrough")
    ct.fit(…)


### Slide 18: Irrelevant Features {#slide-18}

[![Lecture 3, slide 18](../assets/slides/feature-engineering/slide-018.webp)](../assets/slides/feature-engineering/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    Irrelevant Features
    • Use Pearson correlation (for linear relationships) or Spearman rank correlation
    (for monotonic relationships).
    • Identify features with very low correlation (near zero), indicating weak or no relationship
    with the target variable.
    3/2/2026 18


### Slide 19: Irrelevant Features {#slide-19}

[![Lecture 3, slide 19](../assets/slides/feature-engineering/slide-019.webp)](../assets/slides/feature-engineering/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Irrelevant Features
    • Plot a correlation matrix heatmap
    • Identify irrelevant features with weak correlations visually
    3/2/2026 19


### Slide 20: REDUNDANT FEATURES {#slide-20}

[![Lecture 3, slide 20](../assets/slides/feature-engineering/slide-020.webp)](../assets/slides/feature-engineering/slide-020.webp)

??? note "Extracted slide text (slide 20)"

    REDUNDANT FEATURES
    Types of Redundancy
    • Exact Redundancy
    • Functional Redundancy
    • Statistical Redundancy
    Identifying Redundant Features
    • Statistical methods
    • Other methods
    Handling
    • Remove Redundant Features
    • Combine Redundant Features


### Slide 21: Slide 21 {#slide-21}

[![Lecture 3, slide 21](../assets/slides/feature-engineering/slide-021.webp)](../assets/slides/feature-engineering/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Feature Reduction by Grouping {#slide-22}

[![Lecture 3, slide 22](../assets/slides/feature-engineering/slide-022.webp)](../assets/slides/feature-engineering/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: Feature Reduction by Grouping: Python Example {#slide-23}

[![Lecture 3, slide 23](../assets/slides/feature-engineering/slide-023.webp)](../assets/slides/feature-engineering/slide-023.webp)

??? note "Extracted slide text (slide 23)"

    Feature Reduction by Grouping: Python Example


### Slide 24: Feature Selection {#slide-24}

[![Lecture 3, slide 24](../assets/slides/feature-engineering/slide-024.webp)](../assets/slides/feature-engineering/slide-024.webp)

??? note "Extracted slide text (slide 24)"

    Feature Selection
    ▪ Definition:
    o Choosing an optimal subset of features according to an objective function
    ▪ Objectives:
    o To reduce dimensionality and remove noise
    o To improve machine learning performance
    ✓ Speed of learning and inference Not always!!
    ✓ Predictive accuracy
    ✓ Simplicity and comprehensibility of predicted results


### Slide 25: Feature Selection Techniques {#slide-25}

[![Lecture 3, slide 25](../assets/slides/feature-engineering/slide-025.webp)](../assets/slides/feature-engineering/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Feature Selection using {#slide-26}

[![Lecture 3, slide 26](../assets/slides/feature-engineering/slide-026.webp)](../assets/slides/feature-engineering/slide-026.webp)

??? note "Extracted slide text (slide 26)"

    Feature Selection using
    Random Features
    ◼Step 1) Add a random feature
    (noise).
    ◼Step 2) Train a model on the new
    dataset.
    ◼Step 3) Measure feature importance
    (can use shuffle feature importance)
    ◼Step 4) Discard original features that
    rank below the random feature.
    ◼Step 5) Repeat until convergence.


### Slide 27: Dimensionality Reduction {#slide-27}

[![Lecture 3, slide 27](../assets/slides/feature-engineering/slide-027.webp)](../assets/slides/feature-engineering/slide-027.webp)

??? note "Extracted slide text (slide 27)"

    Dimensionality Reduction
    •Principal Component Analysis (PCA)
    •reduces dimensionality by transforming
    it into a new set of variables, the
    principal components, which are linear
    combinations of the original variables.
    •t-Distributed Stochastic Neighbor
    Embedding (t-SNE)
    •used for exploratory data analysis to
    reduce the dimensionality of data for
    visualization.


### Slide 28: FEATURE REDUCTIONUSING PCA {#slide-28}

[![Lecture 3, slide 28](../assets/slides/feature-engineering/slide-028.webp)](../assets/slides/feature-engineering/slide-028.webp)

??? note "Extracted slide text (slide 28)"

    FEATURE REDUCTIONUSING PCA
    Apply PCA transformation to extract principal components.
    Analyze the explained variance ratio to determine how many components
    capture most of the information.
    Features that contribute low variance to principal components can be removed.


### Slide 29: SUPERVISED FEATURE SELECTION METHODS {#slide-29}

[![Lecture 3, slide 29](../assets/slides/feature-engineering/slide-029.webp)](../assets/slides/feature-engineering/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    SUPERVISED FEATURE SELECTION METHODS


### Slide 30: Feature Selection using Filtering {#slide-30}

[![Lecture 3, slide 30](../assets/slides/feature-engineering/slide-030.webp)](../assets/slides/feature-engineering/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    Feature Selection using Filtering
    o Model agnostic: work independently of any machine learning
    algorithm (AI model).
    o Selects (“filters”) features based on attributes of the feature.
    o Can detect constant, duplicated, and correlated features.
    o Usually not the best performance in terms of reducing features.
    o Could be used for preliminary screening: the first step for feature
    reduction as it deals with multicollinearity of the features


### Slide 31: Filtering: Example {#slide-31}

[![Lecture 3, slide 31](../assets/slides/feature-engineering/slide-031.webp)](../assets/slides/feature-engineering/slide-031.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 32: WRAPPER METHODS FOR FEATURE SELECTION {#slide-32}

[![Lecture 3, slide 32](../assets/slides/feature-engineering/slide-032.webp)](../assets/slides/feature-engineering/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    WRAPPER METHODS FOR FEATURE SELECTION
    Consider the selection of features as a search problem
    A predictive model is used to assess the combination of features and assign
    a score based on model accuracy.
    Search for the best feature subset can be done using forward selection,
    backward elimination, or recursive feature elimination (RFE).


### Slide 33: Wrapper Feature {#slide-33}

[![Lecture 3, slide 33](../assets/slides/feature-engineering/slide-033.webp)](../assets/slides/feature-engineering/slide-033.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 34: Slide 34 {#slide-34}

[![Lecture 3, slide 34](../assets/slides/feature-engineering/slide-034.webp)](../assets/slides/feature-engineering/slide-034.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 35: Stepwise Feature Selection {#slide-35}

[![Lecture 3, slide 35](../assets/slides/feature-engineering/slide-035.webp)](../assets/slides/feature-engineering/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Stepwise Feature Selection
    • Step-by-step iterative construction of a
    model by selecting independent variables
    to be used in a final model.
    • Is used as feature selection step before
    classification
    1. Forward Selection
    2. Backward Elimination
    3. Bidirectional Elimination (or Stepwise Selection)


### Slide 36: Forward Feature Selection {#slide-36}

[![Lecture 3, slide 36](../assets/slides/feature-engineering/slide-036.webp)](../assets/slides/feature-engineering/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Forward Feature Selection
    • Start with no features in the model (empty set).
    • In each iteration, keep adding a feature which
    best improves the model till an addition of a new
    feature does not improve model’s performance.
    • Steps:
    1. Start with no features in the model.
    2. Test the addition of each feature using a chosen
    statistical or machine learning model.
    3. Adds feature that improves the model the most
    (i.e., results in largest increase in the fit
    criterion).
    4. Repeat this process until no further significant
    features are found.


### Slide 37: Forward Feature Selection: Python Example {#slide-37}

[![Lecture 3, slide 37](../assets/slides/feature-engineering/slide-037.webp)](../assets/slides/feature-engineering/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Forward Feature Selection: Python Example


### Slide 38: Backward Feature Selection {#slide-38}

[![Lecture 3, slide 38](../assets/slides/feature-engineering/slide-038.webp)](../assets/slides/feature-engineering/slide-038.webp)

??? note "Extracted slide text (slide 38)"

    Backward Feature Selection
    • Start with all features and remove the least
    significant feature at each iteration.
    • Repeat until no improvement is observed on
    removal of features
    • Steps:
    1. Start with all candidate features.
    2. Remove the least significant feature (i.e., the one
    that has least effect on the model fit).
    3. Recalculate the fit criterion without this feature and
    determines which feature will be removed next.
    4. Continue until no other features can be removed
    without a significant loss in the model fit.


### Slide 39: Backward Feature Selection: Python Example {#slide-39}

[![Lecture 3, slide 39](../assets/slides/feature-engineering/slide-039.webp)](../assets/slides/feature-engineering/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    Backward Feature Selection: Python Example


### Slide 40: Comparison of forward and backward strategies {#slide-40}

[![Lecture 3, slide 40](../assets/slides/feature-engineering/slide-040.webp)](../assets/slides/feature-engineering/slide-040.webp)

??? note "Extracted slide text (slide 40)"

    Comparison of forward and backward strategies
    Forward selection Backward elimination
    Initialize s={} Initialize s={1,2,…,n}
    Do: Do:
    Add feature to s remove feature from s
    which improves K(s) most which improves K(s) most
    While K(s) can be improved While K(s) can be improved
    • Backward elimination tends to find better models
    – Better at finding models with interacting features
    – But it is frequently too expensive to fit the large
    models at the beginning of search
    • Both can be too greedy.


### Slide 41: Slide 41 {#slide-41}

[![Lecture 3, slide 41](../assets/slides/feature-engineering/slide-041.webp)](../assets/slides/feature-engineering/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 3, slide 42](../assets/slides/feature-engineering/slide-042.webp)](../assets/slides/feature-engineering/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Bidirectional {#slide-43}

[![Lecture 3, slide 43](../assets/slides/feature-engineering/slide-043.webp)](../assets/slides/feature-engineering/slide-043.webp)

??? note "Extracted slide text (slide 43)"

    Bidirectional
    feature
    selection:
    Python
    example


### Slide 44: WRAPPER METHODS {#slide-44}

[![Lecture 3, slide 44](../assets/slides/feature-engineering/slide-044.webp)](../assets/slides/feature-engineering/slide-044.webp)

??? note "Extracted slide text (slide 44)"

    WRAPPER METHODS
    Advantages:
    • Select feature sets that are tailored to a particular model, often leading to better
    model performance.
    • Can detect feature interactions that filter methods might miss.
    Limitations:
    • Can be very computationally intensive, especially with datasets having a large
    number of features.
    • A higher risk of overfitting the feature selection model to the training data.


### Slide 45: Slide 45 {#slide-45}

[![Lecture 3, slide 45](../assets/slides/feature-engineering/slide-045.webp)](../assets/slides/feature-engineering/slide-045.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 46: Slide 46 {#slide-46}

[![Lecture 3, slide 46](../assets/slides/feature-engineering/slide-046.webp)](../assets/slides/feature-engineering/slide-046.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 47: Python code example: SelectKBest {#slide-47}

[![Lecture 3, slide 47](../assets/slides/feature-engineering/slide-047.webp)](../assets/slides/feature-engineering/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    Python code example: SelectKBest
    # Import the necessary sklearn libraries for feature selection
    from sklearn.feature_selection import SelectKBest
    from sklearn.feature_selection import chi2
    # Feature Selection
    test = SelectKBest(score_func=chi2, k=4)
    fit = test.fit(X, y)
    print(fit.scores_)


### Slide 48: Slide 48 {#slide-48}

[![Lecture 3, slide 48](../assets/slides/feature-engineering/slide-048.webp)](../assets/slides/feature-engineering/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Slide 49 {#slide-49}

[![Lecture 3, slide 49](../assets/slides/feature-engineering/slide-049.webp)](../assets/slides/feature-engineering/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: EMBEDDED (INTRINSIC) FEATURE SELECTION: PYTHON CODE {#slide-50}

[![Lecture 3, slide 50](../assets/slides/feature-engineering/slide-050.webp)](../assets/slides/feature-engineering/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    EMBEDDED (INTRINSIC) FEATURE SELECTION: PYTHON CODE


### Slide 51: Feature Importance {#slide-51}

[![Lecture 3, slide 51](../assets/slides/feature-engineering/slide-051.webp)](../assets/slides/feature-engineering/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    Feature Importance
    • Assign a score to features based on how useful they are at predicting a
    target variable
    • Why Feature Importance Matters
    • Model Interpretability
    • Model Simplification
    • Insights and Decision Making
    • Data Reduction
    • Measuring Feature Importance
    • Coefficients in Linear Models
    • Tree-based Metrics
    • Permutation Feature Importance:
    • Model-specific Techniques


### Slide 52: Slide 52 {#slide-52}

[![Lecture 3, slide 52](../assets/slides/feature-engineering/slide-052.webp)](../assets/slides/feature-engineering/slide-052.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 53: Feature Importance {#slide-53}

[![Lecture 3, slide 53](../assets/slides/feature-engineering/slide-053.webp)](../assets/slides/feature-engineering/slide-053.webp)

??? note "Extracted slide text (slide 53)"

    Feature Importance
    Methods commonly used:
    •Permutation feature importance (based on
    the decrease in model performance)
    •SHAP (based on magnitude of feature
    attributions)
    Bothe methods are used on the trained
    model rather than the data


### Slide 54: Permutation feature importance (PFI) {#slide-54}

[![Lecture 3, slide 54](../assets/slides/feature-engineering/slide-054.webp)](../assets/slides/feature-engineering/slide-054.webp)

??? note "Extracted slide text (slide 54)"

    Permutation feature importance (PFI)
    1.Train the Model on the original dataset, which consists of a set of features and a target variable.
    2.Evaluate Original Performance using a chosen metric (like accuracy for classification or MSE for regression).
    3.Permute Feature: Shuffle one feature at a time randomly to break relationship between feature and target
    variable.
    4.Evaluate Performance After Permutation.
    5.Calculate Importance Score as difference in the evaluation metric between original dataset and the shuffled
    dataset. A drop in model performance indicates that the model relied on the feature for making its predictions.


### Slide 55: Performance drop is low  {#slide-55}

[![Lecture 3, slide 55](../assets/slides/feature-engineering/slide-055.webp)](../assets/slides/feature-engineering/slide-055.webp)

??? note "Extracted slide text (slide 55)"

    •Performance drop is low →
    Feature has low influence on
    the model’s predictions.
    •Performance drop is high →
    Feature has high influence on
    the model’s predictions.


### Slide 56: Permutation feature importance (PFI) {#slide-56}

[![Lecture 3, slide 56](../assets/slides/feature-engineering/slide-056.webp)](../assets/slides/feature-engineering/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    Permutation feature importance (PFI)


### Slide 57: Permutation feature importance (PFI) {#slide-57}

[![Lecture 3, slide 57](../assets/slides/feature-engineering/slide-057.webp)](../assets/slides/feature-engineering/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    Permutation feature importance (PFI)


### Slide 58: Feature importance : Python code {#slide-58}

[![Lecture 3, slide 58](../assets/slides/feature-engineering/slide-058.webp)](../assets/slides/feature-engineering/slide-058.webp)

??? note "Extracted slide text (slide 58)"

    Feature importance : Python code


### Slide 59: SHAP (SHapley Additive exPlanations) {#slide-59}

[![Lecture 3, slide 59](../assets/slides/feature-engineering/slide-059.webp)](../assets/slides/feature-engineering/slide-059.webp)

??? note "Extracted slide text (slide 59)"

    SHAP (SHapley Additive exPlanations)
    •Core Concept of SHAP
    –Assess contribution of each feature to prediction by comparing what a model predicts with
    and without the feature.
    •How SHAP Works
    –Can be applied to any machine learning model
    –Features are considered "players" in a game where the payout is the prediction. The Shapley
    value is a fair way to distribute the "payout" among the features.
    –Considers all possible subsets (the power set) of features, which becomes computationally
    expensive as the number of features grows.
    –Explain the prediction by quantifying contribution of each feature to the difference between
    actual prediction and average prediction over the dataset.
    –Aggregating SHAP values across dataset can provide global insights into feature importance.


### Slide 60: SHAP: Python Code Example {#slide-60}

[![Lecture 3, slide 60](../assets/slides/feature-engineering/slide-060.webp)](../assets/slides/feature-engineering/slide-060.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 61: Slide 61 {#slide-61}

[![Lecture 3, slide 61](../assets/slides/feature-engineering/slide-061.webp)](../assets/slides/feature-engineering/slide-061.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 62: Feature Ranking {#slide-62}

[![Lecture 3, slide 62](../assets/slides/feature-engineering/slide-062.webp)](../assets/slides/feature-engineering/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Example: Feature Ranking {#slide-63}

[![Lecture 3, slide 63](../assets/slides/feature-engineering/slide-063.webp)](../assets/slides/feature-engineering/slide-063.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 64: Summary {#slide-64}

[![Lecture 3, slide 64](../assets/slides/feature-engineering/slide-064.webp)](../assets/slides/feature-engineering/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Key Takeaways {#slide-65}

[![Lecture 3, slide 65](../assets/slides/feature-engineering/slide-065.webp)](../assets/slides/feature-engineering/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 66: Slide 66 {#slide-66}

[![Lecture 3, slide 66](../assets/slides/feature-engineering/slide-066.webp)](../assets/slides/feature-engineering/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Questions {#slide-67}

[![Lecture 3, slide 67](../assets/slides/feature-engineering/slide-067.webp)](../assets/slides/feature-engineering/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

