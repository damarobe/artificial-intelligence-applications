# 11. AI Explainability

*Artificial Intelligence Applications — Lecture 11*

![Title slide](../assets/slides/explainability/slide-001.webp)

## Overview

Interpretability, feature importance, LIME, SHAP, Grad-CAM and counterfactuals. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **SHAP** in the context of ai explainability.
- Explain or apply **LIME** in the context of ai explainability.
- Explain or apply **Grad-CAM** in the context of ai explainability.
- Explain or apply **Feature importance** in the context of ai explainability.

## Key concepts and cross-references

- [SHAP](../concepts/shap.md)
- [LIME](../concepts/lime.md)
- [Grad-CAM](../concepts/grad-cam.md)
- [Feature importance](../concepts/feature-importance.md)
- [Counterfactual explanations](../concepts/counterfactual.md)

## Related lectures

- [Lecture 1: Decision Trees](decision-trees.md)
- [Lecture 3: Feature Engineering](feature-engineering.md)
- [Lecture 9: Convolutional Neural Networks](cnn.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### AI Explainability

A lightweight, hands-on tutorial on explainable AI for students: shortcut learning, glass-box models, permutation importance, partial dependence and ICE, LIME, Shapley values and counterfactual explanations, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/ai-explainability/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/ai-explainability.md)

<small>Approximately 35 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/ai-explainability/index.html" title="Preview of AI Explainability interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Explainable AI: Why Did the AI Decide That?**](../animations/explainable-ai.md) — See how model decisions can be interpreted and scrutinized. 

<a class="md-button md-button--primary" href="../../animations/apps/explainable-ai/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Explainable AI: Why Did the AI Decide That? ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/explainable-ai/index.html" title="Explainable AI: Why Did the AI Decide That?: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive AI Explainability laboratory" src="../../interactive/features/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/features/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**77 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2:  Introduction to Explainable AI (xAI) {#slide-2}

[![Lecture 11, slide 2](../assets/slides/explainability/slide-002.webp)](../assets/slides/explainability/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    • Introduction to Explainable AI (xAI)
    • Black Box vs White Box
    • Concepts & Taxonomy of xAI
    • Techniques and Methods for AI Explainability
    • Permutation Feature Importance
    • Partial Dependence Plots
    • Shapley ValuesContents
    • Counterfactual Examples
    • Saliency Maps
    • LIME
    • Grad-CAM
    • Concept Attribution
    • Explainability Metrics


### Slide 3: Slide 3 {#slide-3}

[![Lecture 11, slide 3](../assets/slides/explainability/slide-003.webp)](../assets/slides/explainability/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Black Box AI {#slide-4}

[![Lecture 11, slide 4](../assets/slides/explainability/slide-004.webp)](../assets/slides/explainability/slide-004.webp)

??? note "Extracted slide text (slide 4)"

    Black Box AI
    • Training Data: Initial input into the machine
    learning process, used to train the AI model.
    • Learning Process: Internal workings of how
    decisions are made are not clear or accessible.
    • Output: predictions or decisions based on
    new data it receives.
    • User Interaction: The user interacts with the
    output without clear visibility into why or how
    the model arrived at its conclusions.


### Slide 5: What Is an Explanation {#slide-5}

[![Lecture 11, slide 5](../assets/slides/explainability/slide-005.webp)](../assets/slides/explainability/slide-005.webp)

??? note "Extracted slide text (slide 5)"

    What Is an Explanation?
    • An explanation is the answer to a why-question
    • Why did not the treatment work on the patient?
    • Why was my loan rejected?


### Slide 6: What is Explainable AI (XAI) {#slide-6}

[![Lecture 11, slide 6](../assets/slides/explainability/slide-006.webp)](../assets/slides/explainability/slide-006.webp)


> **🎞️ Related animation:** [Explainable AI: Why Did the AI Decide That?](../animations/explainable-ai.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 6)"

    What is Explainable AI (XAI)?
    • Most AI models are unable to
    explain their decisions and actions.
    – Deep Neural Networks are black
    boxes.
    • Demand for transparency and
    explainability has been increasing.
    • Goal: create AI systems whose
    learned models and decisions can be
    understood, explained and verified
    by end users.


### Slide 7: Explainable AI: White Box AI {#slide-7}

[![Lecture 11, slide 7](../assets/slides/explainability/slide-007.webp)](../assets/slides/explainability/slide-007.webp)

??? note "Extracted slide text (slide 7)"

    Explainable AI: White Box AI
    • Input Data: As in black box AI, uses the same
    training data.
    • Learning Process: Integration of explainability.
    • Explainable Model: Provides insights into its
    workings, for understanding model's decision-
    making process.
    • Explanation Interface: Present the model’s
    decision-making process in a human-
    understandable form.
    • Output: Decision with explanations that make
    the results interpretable.
    • User Interaction: User sees outcome and
    understands the reason behind it.


### Slide 8: Slide 8 {#slide-8}

[![Lecture 11, slide 8](../assets/slides/explainability/slide-008.webp)](../assets/slides/explainability/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: Slide 9 {#slide-9}

[![Lecture 11, slide 9](../assets/slides/explainability/slide-009.webp)](../assets/slides/explainability/slide-009.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 10: How XAI works {#slide-10}

[![Lecture 11, slide 10](../assets/slides/explainability/slide-010.webp)](../assets/slides/explainability/slide-010.webp)

??? note "Extracted slide text (slide 10)"

    How XAI works?
    Human
    explanations
    can be
    inaccurate
    and biased


### Slide 11: Workflow of Explainable AI – Data Analytics {#slide-11}

[![Lecture 11, slide 11](../assets/slides/explainability/slide-011.webp)](../assets/slides/explainability/slide-011.webp)

??? note "Extracted slide text (slide 11)"

    Workflow of Explainable AI – Data Analytics
    Learn a model to Explain decisions, Use explanation to
    perform the task actions to the user perform a task
    Two trucks performing a
    Data loading activity Recommend An analyst is looking Explaina
    Explainable Explanation for items of interestAnalytics ble Model Interface Explanation in massive ModelClassification multimedia data sets
    Learning ©GettyImages
    Task
    Multimedia Data
    Classifies items of Explains why/why not Analyst decides
    interest in large for recommended which items to
    dataset items report, pursue


### Slide 12: Slide 12 {#slide-12}

[![Lecture 11, slide 12](../assets/slides/explainability/slide-012.webp)](../assets/slides/explainability/slide-012.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 13: Slide 13 {#slide-13}

[![Lecture 11, slide 13](../assets/slides/explainability/slide-013.webp)](../assets/slides/explainability/slide-013.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 14: Slide 14 {#slide-14}

[![Lecture 11, slide 14](../assets/slides/explainability/slide-014.webp)](../assets/slides/explainability/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Slide 15 {#slide-15}

[![Lecture 11, slide 15](../assets/slides/explainability/slide-015.webp)](../assets/slides/explainability/slide-015.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 16: Slide 16 {#slide-16}

[![Lecture 11, slide 16](../assets/slides/explainability/slide-016.webp)](../assets/slides/explainability/slide-016.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 17: Slide 17 {#slide-17}

[![Lecture 11, slide 17](../assets/slides/explainability/slide-017.webp)](../assets/slides/explainability/slide-017.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 18: Example of Explainable Model {#slide-18}

[![Lecture 11, slide 18](../assets/slides/explainability/slide-018.webp)](../assets/slides/explainability/slide-018.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 19: Result of AI Interpretation {#slide-19}

[![Lecture 11, slide 19](../assets/slides/explainability/slide-019.webp)](../assets/slides/explainability/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Result of AI Interpretation
    • statistics for each featureFeature summary • feature importance
    statistic: • pairwise feature interaction
    Feature summary • Feature vs average predicted outcome
    visualization:
    • weights in linear models
    Model internals: • tree structure (nodes and splits) of decision trees.
    • counterfactual explanations: finds a similar data point by
    changing features for which predicted outcome changes Data point:
    • prototypes of predicted classes.


### Slide 20: XAI Approaches {#slide-20}

[![Lecture 11, slide 20](../assets/slides/explainability/slide-020.webp)](../assets/slides/explainability/slide-020.webp)

??? note "Extracted slide text (slide 20)"

    XAI Approaches
    • Ante hoc (‘before’) - integrated, intrinsic, built-in:
    – Integrates explainability directly into the model's
    architecture.
    • Post-hoc (‘after’):
    – Apply to already developed model to understand how
    one produces predictions for given input.
    – Produce a separate algorithm which reads the end-to-
    end process.


### Slide 21: Slide 21 {#slide-21}

[![Lecture 11, slide 21](../assets/slides/explainability/slide-021.webp)](../assets/slides/explainability/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Intrinsic Explanations in Various AI  ML Models {#slide-22}

[![Lecture 11, slide 22](../assets/slides/explainability/slide-022.webp)](../assets/slides/explainability/slide-022.webp)

??? note "Extracted slide text (slide 22)"

    Intrinsic Explanations in Various AI & ML Models
    Linear Regression Model
    • Output y is a weighted sum of input features
    x1 and x2, plus an intercept w0.
    • The weights w1 and w2 represent the
    influence of each feature on the output.
    • Interpretability: Each weight directly
    indicates the effect of changing that feature
    by one unit on the output, and the model is
    straightforward to visualize and understand.
    22 https://www.sciencedirect.com/science/article/pii/S1566253519308103#fig0001


### Slide 23: Slide 23 {#slide-23}

[![Lecture 11, slide 23](../assets/slides/explainability/slide-023.webp)](../assets/slides/explainability/slide-023.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 24: Intrinsic Explanations in Various AI  ML Models {#slide-24}

[![Lecture 11, slide 24](../assets/slides/explainability/slide-024.webp)](../assets/slides/explainability/slide-024.webp)

??? note "Extracted slide text (slide 24)"

    Intrinsic Explanations in Various AI & ML Models
    Decision Tree
    • The decision tree uses a series of
    binary decisions based on feature
    thresholds to classify data points.
    • Each node in the tree represents a
    decision point, leading to different
    outcomes or classes.
    • Interpretability: Decision trees are
    easy to interpret because each
    path from the root to a leaf
    represents a clear rule that can be
    verbalized (e.g., if x2 is greater
    than y, then class 0).
    24 https://www.sciencedirect.com/science/article/pii/S1566253519308103#fig0001


### Slide 25: Slide 25 {#slide-25}

[![Lecture 11, slide 25](../assets/slides/explainability/slide-025.webp)](../assets/slides/explainability/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Intrinsic Explanations in Various AI  ML Models {#slide-26}

[![Lecture 11, slide 26](../assets/slides/explainability/slide-026.webp)](../assets/slides/explainability/slide-026.webp)

??? note "Extracted slide text (slide 26)"

    Intrinsic Explanations in Various AI & ML Models
    k-Nearest Neighbors (k-NN)
    • Classifies a new instance
    based on the majority vote
    of its k nearest neighbors
    in feature space.
    • Interpretability: prediction
    uses most common class
    among nearest training
    examples.
    26 https://www.sciencedirect.com/science/article/pii/S1566253519308103#fig0001


### Slide 27: Slide 27 {#slide-27}

[![Lecture 11, slide 27](../assets/slides/explainability/slide-027.webp)](../assets/slides/explainability/slide-027.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 28: Slide 28 {#slide-28}

[![Lecture 11, slide 28](../assets/slides/explainability/slide-028.webp)](../assets/slides/explainability/slide-028.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 29: Slide 29 {#slide-29}

[![Lecture 11, slide 29](../assets/slides/explainability/slide-029.webp)](../assets/slides/explainability/slide-029.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 30: Slide 30 {#slide-30}

[![Lecture 11, slide 30](../assets/slides/explainability/slide-030.webp)](../assets/slides/explainability/slide-030.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 31: Slide 31 {#slide-31}

[![Lecture 11, slide 31](../assets/slides/explainability/slide-031.webp)](../assets/slides/explainability/slide-031.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 32: Post-hoc Techniques: Model-agnostic {#slide-32}

[![Lecture 11, slide 32](../assets/slides/explainability/slide-032.webp)](../assets/slides/explainability/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Post-hoc Techniques: Model-agnostic
    Techniques used in model-agnostic approach aim to extract rules
    or an approximate interpretable model from the original model.
    – For example, “Local Interpretable Model-Agnostic Explanations” (LIME):


### Slide 33: Types of Explainability: Global vs. Local {#slide-33}

[![Lecture 11, slide 33](../assets/slides/explainability/slide-033.webp)](../assets/slides/explainability/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Types of Explainability: Global vs. Local


### Slide 34: Explainability in Deep Learning {#slide-34}

[![Lecture 11, slide 34](../assets/slides/explainability/slide-034.webp)](../assets/slides/explainability/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Explainability in Deep Learning
    • Convolutional Neural Networks (CNNs):
    • Saliency maps and class activation maps
    highlight areas of an image most influential
    to the model's predictions.
    • Saliency maps highlight the most important
    regions or features in input data that
    contribute to a model's prediction.
    • Class activation maps are used to determine
    the discriminative image regions used by a
    CNN model to classify images.


### Slide 35: Visual Representation - Saliency map {#slide-35}

[![Lecture 11, slide 35](../assets/slides/explainability/slide-035.webp)](../assets/slides/explainability/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Visual Representation - Saliency map
    • Saliency Maps Overview:
    • Highlights influential parts of an input for a neural
    network's decision.
    • Commonly used in vision tasks with convolutional
    neural networks (CNNs).
    • How Saliency Maps Work:
    • Compute the gradient of the output with respect
    to each input pixel.
    • Indicates how changes in pixel intensity influence
    the output classification.
    • Visualized as a heatmap; warmer colors denote
    higher influence.


### Slide 36: Slide 36 {#slide-36}

[![Lecture 11, slide 36](../assets/slides/explainability/slide-036.webp)](../assets/slides/explainability/slide-036.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 37: Slide 37 {#slide-37}

[![Lecture 11, slide 37](../assets/slides/explainability/slide-037.webp)](../assets/slides/explainability/slide-037.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 38: Saliency Map Overlay for Explainability {#slide-38}

[![Lecture 11, slide 38](../assets/slides/explainability/slide-038.webp)](../assets/slides/explainability/slide-038.webp)

??? note "Extracted slide text (slide 38)"

    Saliency Map Overlay for Explainability


### Slide 39: Slide 39 {#slide-39}

[![Lecture 11, slide 39](../assets/slides/explainability/slide-039.webp)](../assets/slides/explainability/slide-039.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 40: Class Activation {#slide-40}

[![Lecture 11, slide 40](../assets/slides/explainability/slide-040.webp)](../assets/slides/explainability/slide-040.webp)

??? note "Extracted slide text (slide 40)"

    Class Activation
    Map via Partial
    Occlusion
    Steps:
    1.Mask part of an image before feeding it into a trained CNN,
    2.Draw a heatmap of class scores for each masked image,
    3.Slide the masked area to a different spot and repeat steps 1 and 2.
    • If the class score for a partially occluded image is different than the true class, then
    the occluded area was likely very important!


### Slide 41: Slide 41 {#slide-41}

[![Lecture 11, slide 41](../assets/slides/explainability/slide-041.webp)](../assets/slides/explainability/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 11, slide 42](../assets/slides/explainability/slide-042.webp)](../assets/slides/explainability/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Slide 43 {#slide-43}

[![Lecture 11, slide 43](../assets/slides/explainability/slide-043.webp)](../assets/slides/explainability/slide-043.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 44: Grad-CAM {#slide-44}

[![Lecture 11, slide 44](../assets/slides/explainability/slide-044.webp)](../assets/slides/explainability/slide-044.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 45: Slide 45 {#slide-45}

[![Lecture 11, slide 45](../assets/slides/explainability/slide-045.webp)](../assets/slides/explainability/slide-045.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 46: Slide 46 {#slide-46}

[![Lecture 11, slide 46](../assets/slides/explainability/slide-046.webp)](../assets/slides/explainability/slide-046.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 47: Slide 47 {#slide-47}

[![Lecture 11, slide 47](../assets/slides/explainability/slide-047.webp)](../assets/slides/explainability/slide-047.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 48: Python code example for PDPs {#slide-48}

[![Lecture 11, slide 48](../assets/slides/explainability/slide-048.webp)](../assets/slides/explainability/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Slide 49 {#slide-49}

[![Lecture 11, slide 49](../assets/slides/explainability/slide-049.webp)](../assets/slides/explainability/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: PDP Example: Iris Dataset {#slide-50}

[![Lecture 11, slide 50](../assets/slides/explainability/slide-050.webp)](../assets/slides/explainability/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    PDP Example: Iris Dataset
    Dataset Composition:
    • 3 species of Iris flowers: Iris setosa, Iris
    virginica, Iris versicolor (50 samples each).
    Features:
    • Sepal length
    • Sepal width
    • Petal length
    • Petal width


### Slide 51: Slide 51 {#slide-51}

[![Lecture 11, slide 51](../assets/slides/explainability/slide-051.webp)](../assets/slides/explainability/slide-051.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 52: Shapley Values {#slide-52}

[![Lecture 11, slide 52](../assets/slides/explainability/slide-052.webp)](../assets/slides/explainability/slide-052.webp)

??? note "Extracted slide text (slide 52)"

    Shapley Values
    • Adopted from game theory to fairly distribute
    total gain among players based on their
    contributions.
    • Explain the contribution of each feature to a
    model's prediction.
    • Ensure that the contribution of each feature is
    fairly considered by looking at all possible
    combinations of features.


### Slide 53: Python Example of SHAP {#slide-53}

[![Lecture 11, slide 53](../assets/slides/explainability/slide-053.webp)](../assets/slides/explainability/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: SHAP on Iris {#slide-54}

[![Lecture 11, slide 54](../assets/slides/explainability/slide-054.webp)](../assets/slides/explainability/slide-054.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 55: Slide 55 {#slide-55}

[![Lecture 11, slide 55](../assets/slides/explainability/slide-055.webp)](../assets/slides/explainability/slide-055.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 56: Explanation (Force Plots) {#slide-56}

[![Lecture 11, slide 56](../assets/slides/explainability/slide-056.webp)](../assets/slides/explainability/slide-056.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 57: Slide 57 {#slide-57}

[![Lecture 11, slide 57](../assets/slides/explainability/slide-057.webp)](../assets/slides/explainability/slide-057.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 58: Counterfactual Explanation {#slide-58}

[![Lecture 11, slide 58](../assets/slides/explainability/slide-058.webp)](../assets/slides/explainability/slide-058.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 59: Slide 59 {#slide-59}

[![Lecture 11, slide 59](../assets/slides/explainability/slide-059.webp)](../assets/slides/explainability/slide-059.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 60: Slide 60 {#slide-60}

[![Lecture 11, slide 60](../assets/slides/explainability/slide-060.webp)](../assets/slides/explainability/slide-060.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 61: Slide 61 {#slide-61}

[![Lecture 11, slide 61](../assets/slides/explainability/slide-061.webp)](../assets/slides/explainability/slide-061.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 62: Slide 62 {#slide-62}

[![Lecture 11, slide 62](../assets/slides/explainability/slide-062.webp)](../assets/slides/explainability/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Slide 63 {#slide-63}

[![Lecture 11, slide 63](../assets/slides/explainability/slide-063.webp)](../assets/slides/explainability/slide-063.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 64: Workflow of LIME {#slide-64}

[![Lecture 11, slide 64](../assets/slides/explainability/slide-064.webp)](../assets/slides/explainability/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Slide 65 {#slide-65}

[![Lecture 11, slide 65](../assets/slides/explainability/slide-065.webp)](../assets/slides/explainability/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 66: LIME with Tabular Data {#slide-66}

[![Lecture 11, slide 66](../assets/slides/explainability/slide-066.webp)](../assets/slides/explainability/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: LIME with Text Data {#slide-67}

[![Lecture 11, slide 67](../assets/slides/explainability/slide-067.webp)](../assets/slides/explainability/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 68: LIME with Image Data {#slide-68}

[![Lecture 11, slide 68](../assets/slides/explainability/slide-068.webp)](../assets/slides/explainability/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 69: Slide 69 {#slide-69}

[![Lecture 11, slide 69](../assets/slides/explainability/slide-069.webp)](../assets/slides/explainability/slide-069.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 70: Explainability Metrics {#slide-70}

[![Lecture 11, slide 70](../assets/slides/explainability/slide-070.webp)](../assets/slides/explainability/slide-070.webp)

??? note "Extracted slide text (slide 70)"

    Explainability Metrics
    • Explainability metrics
    • measure how understandable an AI model or its decisions are to humans,
    • help in the development of more reliable and accountable systems.
    • Metrics:
    • Fidelity
    • Consistency
    • Area Over the Perturbation Curve (AOPC)
    • Faithfullness


### Slide 71: Slide 71 {#slide-71}

[![Lecture 11, slide 71](../assets/slides/explainability/slide-071.webp)](../assets/slides/explainability/slide-071.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 72: Slide 72 {#slide-72}

[![Lecture 11, slide 72](../assets/slides/explainability/slide-072.webp)](../assets/slides/explainability/slide-072.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 73: Slide 73 {#slide-73}

[![Lecture 11, slide 73](../assets/slides/explainability/slide-073.webp)](../assets/slides/explainability/slide-073.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 74: Slide 74 {#slide-74}

[![Lecture 11, slide 74](../assets/slides/explainability/slide-074.webp)](../assets/slides/explainability/slide-074.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 75: Slide 75 {#slide-75}

[![Lecture 11, slide 75](../assets/slides/explainability/slide-075.webp)](../assets/slides/explainability/slide-075.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 76: Slide 76 {#slide-76}

[![Lecture 11, slide 76](../assets/slides/explainability/slide-076.webp)](../assets/slides/explainability/slide-076.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 77: Slide 77 {#slide-77}

[![Lecture 11, slide 77](../assets/slides/explainability/slide-077.webp)](../assets/slides/explainability/slide-077.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

