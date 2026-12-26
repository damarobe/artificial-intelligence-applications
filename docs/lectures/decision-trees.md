# 01. Decision Trees

*Artificial Intelligence Applications — Lecture 1*

![Title slide](../assets/slides/decision-trees/slide-001.webp)

## Overview

Classification trees, splitting criteria, CART, ensembles and Random Forest. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Entropy** in the context of decision trees.
- Explain or apply **Gini impurity** in the context of decision trees.
- Explain or apply **Information gain** in the context of decision trees.
- Explain or apply **CART** in the context of decision trees.

## Key concepts and cross-references

- [Entropy](../concepts/entropy.md)
- [Gini impurity](../concepts/gini.md)
- [Information gain](../concepts/information-gain.md)
- [CART](../concepts/cart.md)
- [Random Forest](../concepts/random-forest.md)

## Related lectures

- [Lecture 3: Feature Engineering](feature-engineering.md)
- [Lecture 6: Regression](regression.md)
- [Lecture 11: AI Explainability](explainability.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Decision Trees

A lightweight, hands-on tutorial on decision trees and random forests for students, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/decision-trees/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/decision-trees.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/decision-trees/index.html" title="Preview of Decision Trees interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Decision Trees**](../animations/decision-trees.md) — Visualize how data is partitioned by a sequence of questions. 
- [**Machine Learning vs Deep Learning**](../animations/ml-vs-dl.md) — Compare conventional feature-driven machine learning and deep representation learning. *(Related film; primary placement: Lecture 7.)*
- [**Overfitting: When AI Memorizes**](../animations/overfitting.md) — Visualize the difference between learning a pattern and memorizing training examples. 
- [**Random Forests**](../animations/random-forests.md) — Watch how multiple randomized decision trees combine their predictions. 
- [**Supervised Learning**](../animations/supervised-learning.md) — Introduce learning from labeled input–output examples. 
- [**Symbolic Artificial Intelligence**](../animations/symbolic-ai.md) — Supplementary extension: transparent, rule-based knowledge representation and reasoning. 

<a class="md-button md-button--primary" href="../../animations/apps/decision-trees/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Decision Trees ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/decision-trees/index.html" title="Decision Trees: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Decision Trees laboratory" src="../../interactive/tree/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/tree/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**85 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Contents {#slide-2}

[![Lecture 1, slide 2](../assets/slides/decision-trees/slide-002.webp)](../assets/slides/decision-trees/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    Contents
    • Understanding of Decision Trees
    • Structure and purpose
    • Key components
    • How to Build Decision Trees
    • Process of constructing a decision tree
    • Splitting criteria & Stopping conditions
    • Types of Decision Trees
    • Classification Trees
    • Regression Trees
    • Ensemble methods
    • Decision Tree Algorithms
    • CART algorithm
    • Random Forest
    • Applications & Limitations


### Slide 3: Machine learning {#slide-3}

[![Lecture 1, slide 3](../assets/slides/decision-trees/slide-003.webp)](../assets/slides/decision-trees/slide-003.webp)


> **🎞️ Related animation:** [Supervised Learning](../animations/supervised-learning.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 3)"

    Machine learning
    • Recognize patterns and make decisions based on
    data without explicit instructions.
    • Main methods:
    • Supervised learning (e.g., Decision Trees)
    • Unsupervised learning
    • Reinforcement learning
    • Models:
    • Support Vector Machine, Random Forest, K-
    Nearest Neighbour, etc.
    • Applications:
    • Product recommendations, prediction,
    automatic translation, image recognition.


### Slide 4:  Traditional programming: rule-based and suited for structured, {#slide-4}

[![Lecture 1, slide 4](../assets/slides/decision-trees/slide-004.webp)](../assets/slides/decision-trees/slide-004.webp)

??? note "Extracted slide text (slide 4)"

    • Traditional programming: rule-based and suited for structured,
    well-defined problems.
    Machine Learning • Machine learning: data-driven and adaptable, making it ideal for
    vs Traditional dynamic, complex applications.
    Programming
    Differences:
    • Traditional Programming:
    • Requires explicit rules and logic defined by a programmer.
    • Program processes input data based on predefined instructions to
    produce an output.
    • Works well for deterministic tasks (e.g., arithmetic calculations).
    • Machine Learning:
    • Learns patterns from data rather than relying on explicit
    programming.
    • Uses input and output data to create a trained model (program).
    • Can adapt automatically to new data without manual reprogramming.


### Slide 5: Slide 5 {#slide-5}

[![Lecture 1, slide 5](../assets/slides/decision-trees/slide-005.webp)](../assets/slides/decision-trees/slide-005.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 6: Section 1 {#slide-6}

[![Lecture 1, slide 6](../assets/slides/decision-trees/slide-006.webp)](../assets/slides/decision-trees/slide-006.webp)

??? note "Extracted slide text (slide 6)"

    Section 1
    Understanding Decision Trees


### Slide 7: Decision Trees: Purpose and Definitions {#slide-7}

[![Lecture 1, slide 7](../assets/slides/decision-trees/slide-007.webp)](../assets/slides/decision-trees/slide-007.webp)


> **🎞️ Related animation:** [Decision Trees](../animations/decision-trees.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 7)"

    Decision Trees: Purpose and Definitions
    • Definitions:
    A flowchart (a directed tree) to show the
    outcomes of related choices
    A hierarchical data structure that represents
    data by implementing a divide and conquer
    strategy
    • Purpose:
    Provide a practical and visual method for
    decision making.
    Simplify complex decision-making processes
    into manageable steps.
    Facilitate analysis of the consequences of
    different actions
    To be used as a non-parametric classification
    and regression method


### Slide 8: COMPONENTS OF A DECISION TREE {#slide-8}

[![Lecture 1, slide 8](../assets/slides/decision-trees/slide-008.webp)](../assets/slides/decision-trees/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: COMPONENTS OF A DECISION TREE {#slide-9}

[![Lecture 1, slide 9](../assets/slides/decision-trees/slide-009.webp)](../assets/slides/decision-trees/slide-009.webp)

??? note "Extracted slide text (slide 9)"

    COMPONENTS OF A DECISION TREE
    • Root Node represents entire dataset and this further
    gets divided into two or more sets
    • Decision Node: when a sub-node splits into sub-
    nodes, then it is called decision node
    • Leaf/Terminal Node: final nodes in a decision tree
    • Branch / Sub-Tree: a section of entire tree is called
    branch or sub-tree
    • Parent Node: A node, which is divided into sub-nodes
    • Child Node: a sub-node of a decision node


### Slide 10: Decision trees {#slide-10}

[![Lecture 1, slide 10](../assets/slides/decision-trees/slide-010.webp)](../assets/slides/decision-trees/slide-010.webp)

??? note "Extracted slide text (slide 10)"

    Decision trees
    Graphical structure that represents decision
    rules and possible outcomes.
    1.How it works:
    Starts from the root node, which represents
    the first decision criterion.
    Each branching point is decision.
    Leaves represent final decision or result.
    2.Usage:
    Classification: Determine which class the
    data belongs to
    Regression: predicting a continuous value.
    3.Advantages and disadvantages:
    Easy to understand, can handle both
    categorical and continuous data.
    Can be prone to overfitting, can become
    very complex with large datasets.


### Slide 11: Meaning of A Decision Tree {#slide-11}

[![Lecture 1, slide 11](../assets/slides/decision-trees/slide-011.webp)](../assets/slides/decision-trees/slide-011.webp)

??? note "Extracted slide text (slide 11)"

    Meaning of A Decision Tree
    • Organizes decision points and outcomes
    hierarchically (top-down) into a clear and
    understandable format.
    • Each branch in the tree corresponds to a
    distinct decision or outcome.
    • Leaf nodes represent the final outcomes or
    classifications (classes) resulting from
    decision-making
    • Visual roadmap of decision pathways.
    • Stakeholders can evaluate consequences of
    different choices and make informed
    decisions based on the tree's structure.


### Slide 12: How Apply for Decision Making {#slide-12}

[![Lecture 1, slide 12](../assets/slides/decision-trees/slide-012.webp)](../assets/slides/decision-trees/slide-012.webp)

??? note "Extracted slide text (slide 12)"

    How Apply for Decision Making?
    Is a person fit or unfit based on age, eating
    habits, and exercise routine?


### Slide 13:  Model highly non-linear data. {#slide-13}

[![Lecture 1, slide 13](../assets/slides/decision-trees/slide-013.webp)](../assets/slides/decision-trees/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    • Model highly non-linear data.
    • Can be used for supervised AND unsupervised
    learning.Scope of
    • Can handle continuous and categorical variables.
    Use • Can handle missing values
    • Scale-invariant


### Slide 14: Example: a predictive model for guiding {#slide-14}

[![Lecture 1, slide 14](../assets/slides/decision-trees/slide-014.webp)](../assets/slides/decision-trees/slide-014.webp)

??? note "Extracted slide text (slide 14)"

    Example: a predictive model for guiding
    marketing or sales strategies
    • Each decision node is represented
    by a question or condition (rule)
    • Branches coming from decision
    nodes represent the possible
    outcomes of the decision.
    • Leaf nodes represent the final
    decisions or classifications, as:
    • "Purchase = Yes"
    or
    • "Purchase = No"


### Slide 15: How to read  understand Decision Trees {#slide-15}

[![Lecture 1, slide 15](../assets/slides/decision-trees/slide-015.webp)](../assets/slides/decision-trees/slide-015.webp)

??? note "Extracted slide text (slide 15)"

    How to read & understand Decision Trees?
    • As Boolean Functions:
    • Decision trees can be interpreted as boolean functions
    • Each decision node represents a condition that evaluates to either true or false
    based on a specific feature or attribute of the data.
    • The outcome of each test determines the decision path through the tree until a leaf
    node is reached
    • Leaf node corresponds to the final decision or classification outcome.
    For predicting whether a customer will purchase a product based on demographic
    information, a boolean function can be constructed


### Slide 16: How to read  understand Decision Trees {#slide-16}

[![Lecture 1, slide 16](../assets/slides/decision-trees/slide-016.webp)](../assets/slides/decision-trees/slide-016.webp)


> **🎞️ Related animation:** [Symbolic Artificial Intelligence](../animations/symbolic-ai.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 16)"

    How to read & understand Decision Trees?
    • As Rules:
    Decision trees can also be interpreted as a set of rules that describe
    the decision-making logic embedded within the tree.
    Each rule corresponds to a path from the root node to a leaf node,
    encapsulating conditions necessary to reach that outcome.
    Rules are expressed in a human-readable format, making them easy
    to understand and interpret.
    The decision tree can be represented as a set of logical (if-then) rules:


### Slide 17: How to read  understand Decision Trees {#slide-17}

[![Lecture 1, slide 17](../assets/slides/decision-trees/slide-017.webp)](../assets/slides/decision-trees/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    How to read & understand Decision Trees?
    • As If-Then Statements:
    • Decision trees can also be understood through if-then statements,
    • Each decision node corresponds to an if condition and each branch
    represents a decision or outcome (then statement).
    • The if-then statements sequentially evaluate the conditions and
    guide the decision-making process.
    • Again, using the previous example:


### Slide 18: Types of Decision Trees {#slide-18}

[![Lecture 1, slide 18](../assets/slides/decision-trees/slide-018.webp)](../assets/slides/decision-trees/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    Types of Decision Trees
    Classification Trees
    • Target is categorical (class)
    Regression Trees
    • Target is continuous (numerical value)
    Ensemble Decision Trees
    • Combine multiple decision trees to improve
    accuracy


### Slide 19: Classification Tree {#slide-19}

[![Lecture 1, slide 19](../assets/slides/decision-trees/slide-019.webp)](../assets/slides/decision-trees/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Classification Tree
    • A classification tree is a type
    of decision tree used for
    categorical target variables.
    • It assigns input data to
    discrete classes or labels
    based on decision rules.
    • Leaf nodes contain the final
    class label or category.


### Slide 20: Regression Tree {#slide-20}

[![Lecture 1, slide 20](../assets/slides/decision-trees/slide-020.webp)](../assets/slides/decision-trees/slide-020.webp)

??? note "Extracted slide text (slide 20)"

    Regression Tree
    • A regression tree is a type of decision
    tree used for predicting continuous
    numerical values.
    • Instead of classifying data into categories,
    it estimates a real number output.
    • Leaf nodes contain the final predicted
    numerical value, often the average of
    data points in that node.


### Slide 21: Ensemble Decision Tree {#slide-21}

[![Lecture 1, slide 21](../assets/slides/decision-trees/slide-021.webp)](../assets/slides/decision-trees/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Section 2 {#slide-22}

[![Lecture 1, slide 22](../assets/slides/decision-trees/slide-022.webp)](../assets/slides/decision-trees/slide-022.webp)

??? note "Extracted slide text (slide 22)"

    Section 2
    Building
    Decision
    Trees


### Slide 23: Building Decision Trees {#slide-23}

[![Lecture 1, slide 23](../assets/slides/decision-trees/slide-023.webp)](../assets/slides/decision-trees/slide-023.webp)

??? note "Extracted slide text (slide 23)"

    Building Decision Trees
    • Create a model that predicts the value
    of a target variable by learning decision
    rules inferred from data features.
    • Decision Trees are constructed by
    splitting dataset into subsets
    according to comparison criterion
    (feature threshold value) or rule
    • This process continues until a certain
    condition is met.


### Slide 24: Building Decision Trees {#slide-24}

[![Lecture 1, slide 24](../assets/slides/decision-trees/slide-024.webp)](../assets/slides/decision-trees/slide-024.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: Slide 25 {#slide-25}

[![Lecture 1, slide 25](../assets/slides/decision-trees/slide-025.webp)](../assets/slides/decision-trees/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Decision Tree Learning (Generation) Algorithm {#slide-26}

[![Lecture 1, slide 26](../assets/slides/decision-trees/slide-026.webp)](../assets/slides/decision-trees/slide-026.webp)

??? note "Extracted slide text (slide 26)"

    Decision Tree Learning (Generation) Algorithm
    1. Start with an empty decision tree
    (undivided feature space) ? ?
    2. Choose ‘optimal’ predictor (data
    feature) on which to split and choose
    ‘optimal’ threshold value for splitting
    by applying a splittingcriterion
    ?
    3. Recurse on on each new node until
    stoppingconditionis met
    Problems:
    • How to select the Best Attribute for
    splitting?
    • When to stop Splitting?


### Slide 27: Type of Splitting {#slide-27}

[![Lecture 1, slide 27](../assets/slides/decision-trees/slide-027.webp)](../assets/slides/decision-trees/slide-027.webp)

??? note "Extracted slide text (slide 27)"

    Type of Splitting
    • Binary
    ○splits each node into at most two sub-groups, and tries to find optimal partitioning),
    or
    • Multiway
    ○splits each node into multiple sub-groups, using as partitions as distinct values


### Slide 28: Slide 28 {#slide-28}

[![Lecture 1, slide 28](../assets/slides/decision-trees/slide-028.webp)](../assets/slides/decision-trees/slide-028.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 29: Splitting Criteria {#slide-29}

[![Lecture 1, slide 29](../assets/slides/decision-trees/slide-029.webp)](../assets/slides/decision-trees/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    Splitting Criteria
    • The "best" split is one that most effectively separates the dataset into
    groups with similar responses or values for the target variable.
    ○Gini Index is a measure of impurity or purity. A Gini Index of 0 implies
    perfect purity, meaning all elements in the subset belong to a single
    class.
    ○Information Gain measures reduction in entropy before and after the
    split. It aims to maximize the certainty or purity of the subsets after the
    split. The higher the information gain, the more effective the split.
    ○Gain Ratio is a modification of information gain that takes into account
    the number and size of branches when splitting. It helps to avoid bias
    towards splits with a large number of outcomes.


### Slide 30: Gini Index (Gini Impurity) {#slide-30}

[![Lecture 1, slide 30](../assets/slides/decision-trees/slide-030.webp)](../assets/slides/decision-trees/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    Gini Index (Gini Impurity)
    • Probability of a specific feature that is classified incorrectly when
    selected randomly
    • Varies between values 0 and 1:
    ○0 - all the elements belong to a specified class or only one class exists there
    ○1 - random distribution of elements across various classes
    ○0.5 - equal distribution of elements over classes.
    • Dataset features with the least value of the Gini Index are preferred


### Slide 31: Entropy {#slide-31}

[![Lecture 1, slide 31](../assets/slides/decision-trees/slide-031.webp)](../assets/slides/decision-trees/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    Entropy
    • A measure of disorder
    • Selects the split which results in most
    homogeneous sub-nodes.
    • Entropy is calculated between 0 and 1
    • 1 means a higher level of disorder


### Slide 32: Information Gain (IG) {#slide-32}

[![Lecture 1, slide 32](../assets/slides/decision-trees/slide-032.webp)](../assets/slides/decision-trees/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Information Gain (IG)
    • Measures how well a given attribute separates the training
    examples according to their target classification.
    • Constructing a decision tree is all about finding an attribute that
    returns the highest information gain and the smallest entropy.
    • An attribute that returns the highest information gain is selected
    for splitting


### Slide 33: Example: Splitting using Information Gain (IG) {#slide-33}

[![Lecture 1, slide 33](../assets/slides/decision-trees/slide-033.webp)](../assets/slides/decision-trees/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Example: Splitting using Information Gain (IG)
    • Two target variable (C) classes: I and II
    • Three attributes (X, Y, Z)
    • Calculate IG for each possible split


### Slide 34: Example: Splitting using Information Gain (IG) {#slide-34}

[![Lecture 1, slide 34](../assets/slides/decision-trees/slide-034.webp)](../assets/slides/decision-trees/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Example: Splitting using Information Gain (IG)
    • Two target variable (C) classes: I and II
    • Three attributes (X, Y, Z)
    • Calculate IG for each possible split


### Slide 35: Splitting example using IG {#slide-35}

[![Lecture 1, slide 35](../assets/slides/decision-trees/slide-035.webp)](../assets/slides/decision-trees/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Splitting example using IG
    • Two target variable (C) classes: I and II
    • Three attributes (X, Y, Z)
    • Calculate IG for each possible split


### Slide 36: Splitting example using IG {#slide-36}

[![Lecture 1, slide 36](../assets/slides/decision-trees/slide-036.webp)](../assets/slides/decision-trees/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Splitting example using IG
    • Select the splitting node with maximum IG value:


### Slide 37: Stopping Criteria {#slide-37}

[![Lecture 1, slide 37](../assets/slides/decision-trees/slide-037.webp)](../assets/slides/decision-trees/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Stopping Criteria
    • Maximum Depth Reached:
    ○The tree stops growing when it
    reaches a predefined depth.
    • Minimum Samples per Leaf:
    ○A node is declared a leaf if it has
    fewer samples than the predefined
    minimum.
    • Purity:
    ○If all samples in a node belong to
    the same class, it becomes a leaf
    node.


### Slide 38:  Decision trees tend to overfit data. {#slide-38}

[![Lecture 1, slide 38](../assets/slides/decision-trees/slide-038.webp)](../assets/slides/decision-trees/slide-038.webp)


> **🎞️ Related animation:** [Overfitting: When AI Memorizes](../animations/overfitting.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 38)"

    • Decision trees tend to overfit data.
    • In worst case, a leaf for each observation – 100%
    accuracy on training data, but much worse on testing
    • Unstable
    • Few changes in data can considerably change a tree.
    • Strategies to control overfitting in decision trees:Decision • Truncation
    • Pruningin
    Overfitting Trees


### Slide 39:  A technique used to stop a decision tree from growing {#slide-39}

[![Lecture 1, slide 39](../assets/slides/decision-trees/slide-039.webp)](../assets/slides/decision-trees/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    • A technique used to stop a decision tree from growing
    too deep.
    Why Truncation is Important?
    • Prevents overfitting by limiting the number of splits
    during tree construction & reducing complexity.Truncation
    • Improves generalization to new, unseen data.
    Methods to Apply Truncationof Decision
    Tree •growingMaximumbeyondDeptha predefinedConstraintdepth.– Stops the tree from
    • Minimum Samples per Leaf – Ensures each leaf
    contains a minimum number of samples.
    • Minimum Information Gain per Split – splits only if
    they provide significant information gain.


### Slide 40: Slide 40 {#slide-40}

[![Lecture 1, slide 40](../assets/slides/decision-trees/slide-040.webp)](../assets/slides/decision-trees/slide-040.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 41: Pruning {#slide-41}

[![Lecture 1, slide 41](../assets/slides/decision-trees/slide-041.webp)](../assets/slides/decision-trees/slide-041.webp)

??? note "Extracted slide text (slide 41)"

    Pruning
    • Let the tree grow to any complexity.
    • Then, cut the branches of the tree in a bottom-up fashion, starting from
    the leaves.
    • More common to avoid overfitting in practical implementations.
    Decision
    of
    Pruning Tree


### Slide 42: Classification using Decision trees {#slide-42}

[![Lecture 1, slide 42](../assets/slides/decision-trees/slide-042.webp)](../assets/slides/decision-trees/slide-042.webp)

??? note "Extracted slide text (slide 42)"

    Classification using Decision trees
    Attribute Selection
    Measure (ASM)


### Slide 43: Decision Tree Explainability {#slide-43}

[![Lecture 1, slide 43](../assets/slides/decision-trees/slide-043.webp)](../assets/slides/decision-trees/slide-043.webp)

??? note "Extracted slide text (slide 43)"

    Decision Tree Explainability
    What is Decision Tree Explainability?
    • How we can understand and interpret the decision-making process of a decision tree.
    • Uses a clear, rule-based structure to explain predictions.
    How Decision Trees Provide Explainability?
    • Rule Extraction – Converts decision paths into IF-THEN rules.
    • Hierarchical Structure – Shows step-by-step feature importance and decision flow.
    • Transparency – Allows users to trace how input features influence the final decision.


### Slide 44: Decision Tree Explainability {#slide-44}

[![Lecture 1, slide 44](../assets/slides/decision-trees/slide-044.webp)](../assets/slides/decision-trees/slide-044.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 45: Section 3 {#slide-45}

[![Lecture 1, slide 45](../assets/slides/decision-trees/slide-045.webp)](../assets/slides/decision-trees/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    Section 3
    Decision Tree Algorithms
    CART (Classification and Regression Trees)


### Slide 46: CART (Classification And Regression Tree) {#slide-46}

[![Lecture 1, slide 46](../assets/slides/decision-trees/slide-046.webp)](../assets/slides/decision-trees/slide-046.webp)

??? note "Extracted slide text (slide 46)"

    CART (Classification And Regression Tree)
    • Produces Binary Classification or
    Regression Trees
    • Depending on whether target
    variable is categorical or numeric
    • Classification Trees are used
    when dependent variable is
    categorical.
    • Regression Trees when
    dependent variable is continuous
    (numerical)
    • No data preprocessing needed


### Slide 47: Educational Video {#slide-47}

[![Lecture 1, slide 47](../assets/slides/decision-trees/slide-047.webp)](../assets/slides/decision-trees/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    Educational Video
    https://www.youtube.com/watch? v=ZVR2Way4nwQ


### Slide 48: What do you remember {#slide-48}

[![Lecture 1, slide 48](../assets/slides/decision-trees/slide-048.webp)](../assets/slides/decision-trees/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: What do you remember {#slide-49}

[![Lecture 1, slide 49](../assets/slides/decision-trees/slide-049.webp)](../assets/slides/decision-trees/slide-049.webp)

??? note "Extracted slide text (slide 49)"

    What do you remember?
    • Decision trees are supervised learning models used for classification and
    regression.
    • They work by asking a sequence of feature-based questions that split the
    data.
    • Each split aims to maximize purity (homogeneity) of the resulting groups.
    • Entropy measures impurity, and Information Gain measures how much a
    split reduces it.
    • The tree is built in a top-down, greedy, recursive manner.
    • Splitting continues until a stopping condition is met (pure node, max depth,
    or no gain).
    • Overfitting occurs when the tree becomes too complex and fits noise.
    • Pruning and stopping rules are used to improve generalization.
    • Decision trees are interpretable and easy to visualize, but can be unstable.
    • Ensemble methods (e.g., Random Forests) reduce this instability.


### Slide 50: CART Classification Example in Python {#slide-50}

[![Lecture 1, slide 50](../assets/slides/decision-trees/slide-050.webp)](../assets/slides/decision-trees/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    CART Classification Example in Python


### Slide 51: Decision Tree Classification Animation (two variables) {#slide-51}

[![Lecture 1, slide 51](../assets/slides/decision-trees/slide-051.webp)](../assets/slides/decision-trees/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    Decision Tree Classification Animation (two variables)


### Slide 52: Adaptation of Decision Tree for Regression {#slide-52}

[![Lecture 1, slide 52](../assets/slides/decision-trees/slide-052.webp)](../assets/slides/decision-trees/slide-052.webp)

??? note "Extracted slide text (slide 52)"

    Adaptation of Decision Tree for Regression
    1. Splitting criteria promoted splits that lead to nodes
    increasingly specialized in a single class.
    A. For classification, purity of the nodes is an indicator the
    performance of the model.
    B. For regression, select a splitting criterion that promotes splits
    that improves the predictive accuracy of the model as measured
    by MSE (Mean Square Error) or MAE (Mean Average Error).
    2. For regression with output in ℝ, we want to label each region
    in the model with a real number - typically the average of the
    output values of the training points contained in the region.


### Slide 53: Slide 53 {#slide-53}

[![Lecture 1, slide 53](../assets/slides/decision-trees/slide-053.webp)](../assets/slides/decision-trees/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: Educational Video {#slide-54}

[![Lecture 1, slide 54](../assets/slides/decision-trees/slide-054.webp)](../assets/slides/decision-trees/slide-054.webp)

??? note "Extracted slide text (slide 54)"

    Educational Video
    https://www.youtube.com/watch?v=UhY5vPfQIrA 54


### Slide 55: Slide 55 {#slide-55}

[![Lecture 1, slide 55](../assets/slides/decision-trees/slide-055.webp)](../assets/slides/decision-trees/slide-055.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 56: What do you remember {#slide-56}

[![Lecture 1, slide 56](../assets/slides/decision-trees/slide-056.webp)](../assets/slides/decision-trees/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    What do you remember?
    • Decision Tree Regression predicts continuous values, not classes.
    Unlike classification trees, the output at each leaf is a number, not a label.
    • The feature space is split into rectangular regions.
    Each split divides the input space along one feature axis using a threshold value.
    • Splits are chosen to minimize prediction error, typically:
    • The goal is to make each region as homogeneous in target values as possible.
    • Predictions at leaf nodes are simple averages.
    Every data point that falls into the same leaf gets the same predicted value, equal to the
    mean of training samples in that leaf.
    • Decision Tree Regression produces piecewise constant functions.
    This behavior explains why ensembles (Random Forests) are needed.


### Slide 57: Learning Regression Trees {#slide-57}

[![Lecture 1, slide 57](../assets/slides/decision-trees/slide-057.webp)](../assets/slides/decision-trees/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    Learning Regression Trees
    The learning algorithms for decision trees in regression tasks
    is:
    1. Start with an empty decision tree (undivided features pace)
    2. Choose a predictor 𝑗 on which to split and choose a threshold
    value 𝑡𝑗 for splitting such that the weighted average MSE of the
    new regions as smallest possible:
    𝑁1 𝑁2
    argmin 𝑁MSE 𝑅1 + 𝑁 MSE(𝑅2) 𝑗,𝑡𝑗
    𝑁 is the where 𝑁𝑖 is the number of training points in 𝑅𝑖 and
    number of points in 𝑅.
    3. Recurse on on each new node until stoppingconditionis met


### Slide 58: Regression Trees Prediction {#slide-58}

[![Lecture 1, slide 58](../assets/slides/decision-trees/slide-058.webp)](../assets/slides/decision-trees/slide-058.webp)

??? note "Extracted slide text (slide 58)"

    Regression Trees Prediction
    For any data point 𝑥𝑖
    1. Traverse the tree until we reach a leaf node.
    2. The predicted value is:
    – Value of the response variable 𝑦𝑖, if a leaf contains a single data
    point
    – Averaged value of the response variable ෝ𝑦𝑖. if leaf contains
    multiple points


### Slide 59: Stopping Condition in Regression {#slide-59}

[![Lecture 1, slide 59](../assets/slides/decision-trees/slide-059.webp)](../assets/slides/decision-trees/slide-059.webp)

??? note "Extracted slide text (slide 59)"

    Stopping Condition in Regression
    Stopping conditions, like maximum depth or minimum number of
    points in region, be applied.
    In the place of purity gain, we can instead compute accuracy gain for
    splitting a region 𝑅
    here MSE – Mean Square Error
    and stop the tree when the gain is less than some pre-defined threshold.


### Slide 60: Regression Trees Prediction (grey scale represents MSE) {#slide-60}

[![Lecture 1, slide 60](../assets/slides/decision-trees/slide-060.webp)](../assets/slides/decision-trees/slide-060.webp)

??? note "Extracted slide text (slide 60)"

    Regression Trees Prediction (grey scale represents MSE)


### Slide 61: Regression Trees Prediction (grey scale represents MSE) {#slide-61}

[![Lecture 1, slide 61](../assets/slides/decision-trees/slide-061.webp)](../assets/slides/decision-trees/slide-061.webp)

??? note "Extracted slide text (slide 61)"

    Regression Trees Prediction (grey scale represents MSE)


### Slide 62: Regression Trees Prediction (grey scale represents MSE) {#slide-62}

[![Lecture 1, slide 62](../assets/slides/decision-trees/slide-062.webp)](../assets/slides/decision-trees/slide-062.webp)

??? note "Extracted slide text (slide 62)"

    Regression Trees Prediction (grey scale represents MSE)


### Slide 63: Regression Trees Prediction (grey scale represents MSE) {#slide-63}

[![Lecture 1, slide 63](../assets/slides/decision-trees/slide-063.webp)](../assets/slides/decision-trees/slide-063.webp)

??? note "Extracted slide text (slide 63)"

    Regression Trees Prediction (grey scale represents MSE)


### Slide 64: Regression Trees Prediction (grey scale represents MSE) {#slide-64}

[![Lecture 1, slide 64](../assets/slides/decision-trees/slide-064.webp)](../assets/slides/decision-trees/slide-064.webp)

??? note "Extracted slide text (slide 64)"

    Regression Trees Prediction (grey scale represents MSE)


### Slide 65: Decision Tree Regression in Python {#slide-65}

[![Lecture 1, slide 65](../assets/slides/decision-trees/slide-065.webp)](../assets/slides/decision-trees/slide-065.webp)

??? note "Extracted slide text (slide 65)"

    Decision Tree Regression in Python


### Slide 66: Slide 66 {#slide-66}

[![Lecture 1, slide 66](../assets/slides/decision-trees/slide-066.webp)](../assets/slides/decision-trees/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Section 4 {#slide-67}

[![Lecture 1, slide 67](../assets/slides/decision-trees/slide-067.webp)](../assets/slides/decision-trees/slide-067.webp)


> **🎞️ Related animation:** [Random Forests](../animations/random-forests.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 67)"

    Section 4
    Ensemble Trees:
    Random Forest


### Slide 68: Slide 68 {#slide-68}

[![Lecture 1, slide 68](../assets/slides/decision-trees/slide-068.webp)](../assets/slides/decision-trees/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 69: Building Decision Tree Ensembles {#slide-69}

[![Lecture 1, slide 69](../assets/slides/decision-trees/slide-069.webp)](../assets/slides/decision-trees/slide-069.webp)

??? note "Extracted slide text (slide 69)"

    Building Decision Tree Ensembles
    Tree Ensembles
    • Combine multiple decision trees to improve
    performance, robustness, and accuracy over a
    single decision tree model.
    • Can reduce the variance, bias, or improve
    predictions.
    Random Forests
    • Known for their simplicity and effectiveness.
    • Strengths: They handle both regression and
    classification tasks well, are robust to outliers,
    and can manage unbalanced data effectively.
    • Application Examples: Credit scoring, medical
    diagnosis, stock market analysis.


### Slide 70: Educational Video {#slide-70}

[![Lecture 1, slide 70](../assets/slides/decision-trees/slide-070.webp)](../assets/slides/decision-trees/slide-070.webp)

??? note "Extracted slide text (slide 70)"

    Educational Video
    https://www.youtube.com/watch?v=v6VJ2RO66Ag 70


### Slide 71: What do you remember {#slide-71}

[![Lecture 1, slide 71](../assets/slides/decision-trees/slide-071.webp)](../assets/slides/decision-trees/slide-071.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 72: What do you remember {#slide-72}

[![Lecture 1, slide 72](../assets/slides/decision-trees/slide-072.webp)](../assets/slides/decision-trees/slide-072.webp)

??? note "Extracted slide text (slide 72)"

    What do you remember?
    • What a Random Forest is: a supervised learning method that combines many decision trees into one
    stronger model (“forest”).
    • Why it works better than a single tree: individual decision trees are high-variance (fragile), and combining
    many trees makes predictions more stable and accurate.
    • How the forest is built (core steps):
    • Bootstrap sampling (bagging): train each tree on a different random sample of the training data
    (sampling with replacement).
    • Random feature selection: at each split, each tree considers only a random subset of features, which
    makes trees less correlated and improves the ensemble.
    • How predictions are combined:
    • Classification: majority vote across trees
    • Regression: average across trees
    • Main takeaway: Random Forest = bagging + feature randomness + aggregation, which typically yields
    better generalization than a single decision tree.


### Slide 73: PAVLOS PROTOPAPAS {#slide-73}

[![Lecture 1, slide 73](../assets/slides/decision-trees/slide-073.webp)](../assets/slides/decision-trees/slide-073.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 74: Random Forest algorithm {#slide-74}

[![Lecture 1, slide 74](../assets/slides/decision-trees/slide-074.webp)](../assets/slides/decision-trees/slide-074.webp)

??? note "Extracted slide text (slide 74)"

    Random Forest algorithm
    • Create a "forest" of decision trees, each trained on
    random subsets of the data and features.
    1. Randomly select samples from the dataset with
    replacement to create multiple datasets.
    2. For each bootstrap sample, construct a
    separate decision tree.
    3. For each decision trees in the forest make
    predictions independently, and the final output
    is determined by majority vote (classification) or
    average (regression).
    4. Combine the predictions of all trees to make a
    final prediction.
    • Combining is done by:
    • averaging (mean) – for regression
    • taking a majority vote (mode) – for classification


### Slide 75: How Random Forest works {#slide-75}

[![Lecture 1, slide 75](../assets/slides/decision-trees/slide-075.webp)](../assets/slides/decision-trees/slide-075.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 76: Slide 76 {#slide-76}

[![Lecture 1, slide 76](../assets/slides/decision-trees/slide-076.webp)](../assets/slides/decision-trees/slide-076.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 77: Random Forest Classifier {#slide-77}

[![Lecture 1, slide 77](../assets/slides/decision-trees/slide-077.webp)](../assets/slides/decision-trees/slide-077.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 78: Random Forest algorithm for Classification {#slide-78}

[![Lecture 1, slide 78](../assets/slides/decision-trees/slide-078.webp)](../assets/slides/decision-trees/slide-078.webp)

??? note "Extracted slide text (slide 78)"

    Random Forest algorithm for Classification


### Slide 79: Random Forest for Classification {#slide-79}

[![Lecture 1, slide 79](../assets/slides/decision-trees/slide-079.webp)](../assets/slides/decision-trees/slide-079.webp)

??? note "Extracted slide text (slide 79)"

    Random Forest for Classification
    Random forest ensemble for
    decision tree classifiers


### Slide 80: Random Forest: Classification Example in Python {#slide-80}

[![Lecture 1, slide 80](../assets/slides/decision-trees/slide-080.webp)](../assets/slides/decision-trees/slide-080.webp)

??? note "Extracted slide text (slide 80)"

    Random Forest: Classification Example in Python


### Slide 81: Random Forest: Regression Example in Python {#slide-81}

[![Lecture 1, slide 81](../assets/slides/decision-trees/slide-081.webp)](../assets/slides/decision-trees/slide-081.webp)

??? note "Extracted slide text (slide 81)"

    Random Forest: Regression Example in Python


### Slide 82: Tuning {#slide-82}

[![Lecture 1, slide 82](../assets/slides/decision-trees/slide-082.webp)](../assets/slides/decision-trees/slide-082.webp)

??? note "Extracted slide text (slide 82)"

    Tuning
    Hyper-
    Parameters
    of Random
    Forests


### Slide 83: Summary: Decision Trees {#slide-83}

[![Lecture 1, slide 83](../assets/slides/decision-trees/slide-083.webp)](../assets/slides/decision-trees/slide-083.webp)

??? note "Extracted slide text (slide 83)"

    Summary: Decision Trees
    • Versatile machine learning models for classification and regression tasks.
    ○Built by recursively splitting data into homogeneous subsets based on
    feature (attribute) values.
    ○Aim to create as pure (homogenous) subsets as possible, stopping
    when specific criteria are met.
    • Types include Classification Trees, Regression Trees, Ensemble methods
    ○Popular algorithms: models like CART.
    ○Ensemble methods like Random Forests, enhance performance by
    combining multiple trees.
    • Widely used for simplicity, interpretability, and effectiveness in handling
    both numerical and categorical data.


### Slide 84: Slide 84 {#slide-84}

[![Lecture 1, slide 84](../assets/slides/decision-trees/slide-084.webp)](../assets/slides/decision-trees/slide-084.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 85: Questions {#slide-85}

[![Lecture 1, slide 85](../assets/slides/decision-trees/slide-085.webp)](../assets/slides/decision-trees/slide-085.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

