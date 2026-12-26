# 07. Artificial Neural Networks

*Artificial Intelligence Applications — Lecture 7*

![Title slide](../assets/slides/neural-networks/slide-001.webp)

## Overview

Network layers, activation functions, recurrent networks, LSTM and GRU. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Artificial neuron** in the context of artificial neural networks.
- Explain or apply **Activation function** in the context of artificial neural networks.
- Explain or apply **Backpropagation** in the context of artificial neural networks.
- Explain or apply **Recurrent neural network** in the context of artificial neural networks.

## Key concepts and cross-references

- [Artificial neuron](../concepts/neuron.md)
- [Activation function](../concepts/activation.md)
- [Backpropagation](../concepts/backpropagation.md)
- [Recurrent neural network](../concepts/rnn.md)
- [LSTM](../concepts/lstm.md)

## Related lectures

- [Lecture 6: Regression](regression.md)
- [Lecture 9: Convolutional Neural Networks](cnn.md)
- [Lecture 8: Reinforcement Learning](reinforcement-learning.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Artificial Neural Networks

A lightweight, hands-on tutorial on artificial neural networks for students, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/neural-networks/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/neural-networks.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

### Recurrent Neural Networks — Beginner

A lightweight, hands-on tutorial on recurrent neural networks for students, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/recurrent-networks/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/recurrent-networks.md)

<small>Approximately 25 minutes · 7 interactive figures+ self-check quiz</small>

### Recurrent Neural Networks — Advanced Primer

An interactive, self-contained scientific article on recurrent neural networks: unrolling, dynamics, backpropagation through time, vanishing gradients, LSTM, architectures and linear recurrences.

<a class="md-button md-button--primary" href="../../tutorials/apps/recurrent-networks-advanced/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/recurrent-networks-advanced.md)

<small>Approximately 40 minutes · 8 interactive figures</small>

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Backpropagation**](../animations/backpropagation.md) — Follow how errors propagate backward through a network to update its weights. 
- [**Deep Learning**](../animations/deep-learning.md) — Follow how successive network layers create increasingly useful representations. 
- [**How Large Language Models Work**](../animations/large-language-models.md) — Supplementary extension: a conceptual view of token-by-token language generation. 
- [**How to Train an AI Model**](../animations/model-training.md) — Review the model-development loop: data preparation, training, loss and evaluation. *(Related film; primary placement: Lecture 3.)*
- [**Inside a Neural Network**](../animations/inside-neural-network.md) — Look inside layers of weighted connections and see how a network learns. 
- [**Loss Functions in Neural Networks**](../animations/loss-functions.md) — Discover how loss functions turn prediction errors into learning signals. *(Related film; primary placement: Lecture 6.)*
- [**Machine Learning vs Deep Learning**](../animations/ml-vs-dl.md) — Compare conventional feature-driven machine learning and deep representation learning. 
- [**Overfitting: When AI Memorizes**](../animations/overfitting.md) — Visualize the difference between learning a pattern and memorizing training examples. *(Related film; primary placement: Lecture 1.)*
- [**Recurrent Neural Networks**](../animations/recurrent-neural-networks.md) — See how a recurrent state transports information through a sequence. 

<a class="md-button md-button--primary" href="../../animations/apps/backpropagation/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Backpropagation ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/backpropagation/index.html" title="Backpropagation: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Artificial Neural Networks laboratory" src="../../interactive/gradient/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/gradient/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**65 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Content {#slide-2}

[![Lecture 7, slide 2](../assets/slides/neural-networks/slide-002.webp)](../assets/slides/neural-networks/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    Content
    • Basic concepts and Neural network
    fundamentals
    • Classical Artificial Neural Network
    • Shallow learning and deep learning
    • Recurrent Neural Networks (RNNs)
    • LSTMs & GRUs


### Slide 3: Slide 3 {#slide-3}

[![Lecture 7, slide 3](../assets/slides/neural-networks/slide-003.webp)](../assets/slides/neural-networks/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Slide 4 {#slide-4}

[![Lecture 7, slide 4](../assets/slides/neural-networks/slide-004.webp)](../assets/slides/neural-networks/slide-004.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 5: What is Neural Network {#slide-5}

[![Lecture 7, slide 5](../assets/slides/neural-networks/slide-005.webp)](../assets/slides/neural-networks/slide-005.webp)


> **🎞️ Related animation:** [Inside a Neural Network](../animations/inside-neural-network.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 5)"

    What is Neural Network?
    • Computational model inspired by the structure and
    function of the human brain.
    • Consists of interconnected nodes (neurons) organized in
    layers: input, hidden, and output layers.
    • Each connection between neurons has an associated
    weight and bias that are learned during training.
    • Neural networks process inputs through weighted
    connections and activation functions to generate outputs.
    • Can learn complex patterns from data through supervised
    or unsupervised learning.
    • Used for classification, regression, and pattern
    recognition tasks in areas like image analysis, text
    processing, and speech recognition.


### Slide 6: Slide 6 {#slide-6}

[![Lecture 7, slide 6](../assets/slides/neural-networks/slide-006.webp)](../assets/slides/neural-networks/slide-006.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 7: Main concepts {#slide-7}

[![Lecture 7, slide 7](../assets/slides/neural-networks/slide-007.webp)](../assets/slides/neural-networks/slide-007.webp)

??? note "Extracted slide text (slide 7)"

    Main concepts
    Y-offsets = biases
    Slopes = weights
    Everything in one layer connected to everything in the next = fully connected network
    No loops = feedforward network
    Values after ReLU (activation functions) = activations
    Values before ReLU = pre-activations
    One hidden layer = shallow neural network
    More than one hidden layer = deep neural network
    Number of hidden units ≈capacity


### Slide 8: Slide 8 {#slide-8}

[![Lecture 7, slide 8](../assets/slides/neural-networks/slide-008.webp)](../assets/slides/neural-networks/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: Slide 9 {#slide-9}

[![Lecture 7, slide 9](../assets/slides/neural-networks/slide-009.webp)](../assets/slides/neural-networks/slide-009.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 10: Slide 10 {#slide-10}

[![Lecture 7, slide 10](../assets/slides/neural-networks/slide-010.webp)](../assets/slides/neural-networks/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: Slide 11 {#slide-11}

[![Lecture 7, slide 11](../assets/slides/neural-networks/slide-011.webp)](../assets/slides/neural-networks/slide-011.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 12: Linear Regression vs Neural Networks: Similarities {#slide-12}

[![Lecture 7, slide 12](../assets/slides/neural-networks/slide-012.webp)](../assets/slides/neural-networks/slide-012.webp)

??? note "Extracted slide text (slide 12)"

    Linear Regression vs Neural Networks: Similarities


### Slide 13: Linear Regression vs Neural Networks: Differences {#slide-13}

[![Lecture 7, slide 13](../assets/slides/neural-networks/slide-013.webp)](../assets/slides/neural-networks/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    Linear Regression vs Neural Networks: Differences


### Slide 14: Types of {#slide-14}

[![Lecture 7, slide 14](../assets/slides/neural-networks/slide-014.webp)](../assets/slides/neural-networks/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Slide 15 {#slide-15}

[![Lecture 7, slide 15](../assets/slides/neural-networks/slide-015.webp)](../assets/slides/neural-networks/slide-015.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 16: Slide 16 {#slide-16}

[![Lecture 7, slide 16](../assets/slides/neural-networks/slide-016.webp)](../assets/slides/neural-networks/slide-016.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 17: How neural network works {#slide-17}

[![Lecture 7, slide 17](../assets/slides/neural-networks/slide-017.webp)](../assets/slides/neural-networks/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    How neural network works?
    • 𝐷𝑜 Outputs, D hidden units, and 𝐷𝑖 inputs
    • e.g., Three inputs, three hidden units, two outputs


### Slide 18: Bias in Neural Networks {#slide-18}

[![Lecture 7, slide 18](../assets/slides/neural-networks/slide-018.webp)](../assets/slides/neural-networks/slide-018.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 19: Activation Functions {#slide-19}

[![Lecture 7, slide 19](../assets/slides/neural-networks/slide-019.webp)](../assets/slides/neural-networks/slide-019.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 20: Slide 20 {#slide-20}

[![Lecture 7, slide 20](../assets/slides/neural-networks/slide-020.webp)](../assets/slides/neural-networks/slide-020.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 21: Slide 21 {#slide-21}

[![Lecture 7, slide 21](../assets/slides/neural-networks/slide-021.webp)](../assets/slides/neural-networks/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Slide 22 {#slide-22}

[![Lecture 7, slide 22](../assets/slides/neural-networks/slide-022.webp)](../assets/slides/neural-networks/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: Slide 23 {#slide-23}

[![Lecture 7, slide 23](../assets/slides/neural-networks/slide-023.webp)](../assets/slides/neural-networks/slide-023.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 24: Training of Neural Networks {#slide-24}

[![Lecture 7, slide 24](../assets/slides/neural-networks/slide-024.webp)](../assets/slides/neural-networks/slide-024.webp)


> **🎞️ Related animation:** [How to Train an AI Model](../animations/model-training.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: Slide 25 {#slide-25}

[![Lecture 7, slide 25](../assets/slides/neural-networks/slide-025.webp)](../assets/slides/neural-networks/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Forward Propagation and Backpropagation {#slide-26}

[![Lecture 7, slide 26](../assets/slides/neural-networks/slide-026.webp)](../assets/slides/neural-networks/slide-026.webp)


> **🎞️ Related animation:** [Backpropagation](../animations/backpropagation.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 26)"

    Forward Propagation and Backpropagation


### Slide 27: Slide 27 {#slide-27}

[![Lecture 7, slide 27](../assets/slides/neural-networks/slide-027.webp)](../assets/slides/neural-networks/slide-027.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 28: Slide 28 {#slide-28}

[![Lecture 7, slide 28](../assets/slides/neural-networks/slide-028.webp)](../assets/slides/neural-networks/slide-028.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 29: Slide 29 {#slide-29}

[![Lecture 7, slide 29](../assets/slides/neural-networks/slide-029.webp)](../assets/slides/neural-networks/slide-029.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 30: Slide 30 {#slide-30}

[![Lecture 7, slide 30](../assets/slides/neural-networks/slide-030.webp)](../assets/slides/neural-networks/slide-030.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 31: Loss function {#slide-31}

[![Lecture 7, slide 31](../assets/slides/neural-networks/slide-031.webp)](../assets/slides/neural-networks/slide-031.webp)


> **🎞️ Related animation:** [Loss Functions in Neural Networks](../animations/loss-functions.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 31)"

    Loss function
    • Training dataset of I pairs of input/output examples:
    • Loss function or cost function measures how bad model is:
    Returns a scalar that is
    smaller when model maps
    inputs to outputs better
    • Find the parameters that minimize the loss:


### Slide 32: Examples of Loss Functions: MSE {#slide-32}

[![Lecture 7, slide 32](../assets/slides/neural-networks/slide-032.webp)](../assets/slides/neural-networks/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Examples of Loss Functions: MSE


### Slide 33: Examples of Loss Functions: Binary Cross-entropy {#slide-33}

[![Lecture 7, slide 33](../assets/slides/neural-networks/slide-033.webp)](../assets/slides/neural-networks/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Examples of Loss Functions: Binary Cross-entropy


### Slide 34: Examples of Loss Functions: Cross-entropy {#slide-34}

[![Lecture 7, slide 34](../assets/slides/neural-networks/slide-034.webp)](../assets/slides/neural-networks/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Examples of Loss Functions: Cross-entropy


### Slide 35: Slide 35 {#slide-35}

[![Lecture 7, slide 35](../assets/slides/neural-networks/slide-035.webp)](../assets/slides/neural-networks/slide-035.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 36: Slide 36 {#slide-36}

[![Lecture 7, slide 36](../assets/slides/neural-networks/slide-036.webp)](../assets/slides/neural-networks/slide-036.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 37: Hyperparameters of {#slide-37}

[![Lecture 7, slide 37](../assets/slides/neural-networks/slide-037.webp)](../assets/slides/neural-networks/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Hyperparameters of
    Neural Networks
    • K layers = depth of network
    • hidden units per layer = width of network 𝐷𝑘
    • Type of activation function
    • These are called hyperparameters – chosen before training the network
    • Can try retraining with different hyperparameters – hyperparameter
    optimization or hyperparameter search


### Slide 38: Slide 38 {#slide-38}

[![Lecture 7, slide 38](../assets/slides/neural-networks/slide-038.webp)](../assets/slides/neural-networks/slide-038.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 39: Common problems: underfitting  overfitting {#slide-39}

[![Lecture 7, slide 39](../assets/slides/neural-networks/slide-039.webp)](../assets/slides/neural-networks/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    Common problems: underfitting & overfitting


### Slide 40: Slide 40 {#slide-40}

[![Lecture 7, slide 40](../assets/slides/neural-networks/slide-040.webp)](../assets/slides/neural-networks/slide-040.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 41: Dropout {#slide-41}

[![Lecture 7, slide 41](../assets/slides/neural-networks/slide-041.webp)](../assets/slides/neural-networks/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 7, slide 42](../assets/slides/neural-networks/slide-042.webp)](../assets/slides/neural-networks/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: For better {#slide-43}

[![Lecture 7, slide 43](../assets/slides/neural-networks/slide-043.webp)](../assets/slides/neural-networks/slide-043.webp)

??? note "Extracted slide text (slide 43)"

    For better
    understanding
    Interactive playgound
    • https://playground.tensorflow.org


### Slide 44: Slide 44 {#slide-44}

[![Lecture 7, slide 44](../assets/slides/neural-networks/slide-044.webp)](../assets/slides/neural-networks/slide-044.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 45: Slide 45 {#slide-45}

[![Lecture 7, slide 45](../assets/slides/neural-networks/slide-045.webp)](../assets/slides/neural-networks/slide-045.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 46: Slide 46 {#slide-46}

[![Lecture 7, slide 46](../assets/slides/neural-networks/slide-046.webp)](../assets/slides/neural-networks/slide-046.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 47: Recurrent Neural Networks (RNNs) {#slide-47}

[![Lecture 7, slide 47](../assets/slides/neural-networks/slide-047.webp)](../assets/slides/neural-networks/slide-047.webp)


> **🎞️ Related animation:** [Recurrent Neural Networks](../animations/recurrent-neural-networks.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 47)"

    Recurrent Neural Networks (RNNs)
    1.Definition:
    • Neural networks that have a memory function that allows
    them to store and use information from previous steps.
    2.How it works:
    • Unlike simple neural networks, RNNs remember information
    over time.
    • Can deal with time series data such as text or audio.
    3.Usage:
    • Text generation, translation, sentiment analysis.
    • Sound recognition, music generation.
    4.Advantages and disadvantages:
    • Advantages: Ability to handle long periods of dependence.
    • Disadvantages: Complex training, prone to over-adaptation,
    difficult to manage with very long time intervals.


### Slide 48: Slide 48 {#slide-48}

[![Lecture 7, slide 48](../assets/slides/neural-networks/slide-048.webp)](../assets/slides/neural-networks/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Slide 49 {#slide-49}

[![Lecture 7, slide 49](../assets/slides/neural-networks/slide-049.webp)](../assets/slides/neural-networks/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: Slide 50 {#slide-50}

[![Lecture 7, slide 50](../assets/slides/neural-networks/slide-050.webp)](../assets/slides/neural-networks/slide-050.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 51: Slide 51 {#slide-51}

[![Lecture 7, slide 51](../assets/slides/neural-networks/slide-051.webp)](../assets/slides/neural-networks/slide-051.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 52: Slide 52 {#slide-52}

[![Lecture 7, slide 52](../assets/slides/neural-networks/slide-052.webp)](../assets/slides/neural-networks/slide-052.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 53: Slide 53 {#slide-53}

[![Lecture 7, slide 53](../assets/slides/neural-networks/slide-053.webp)](../assets/slides/neural-networks/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: Slide 54 {#slide-54}

[![Lecture 7, slide 54](../assets/slides/neural-networks/slide-054.webp)](../assets/slides/neural-networks/slide-054.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 55: Long Short-Term Memory Networks (LSTM) {#slide-55}

[![Lecture 7, slide 55](../assets/slides/neural-networks/slide-055.webp)](../assets/slides/neural-networks/slide-055.webp)

??? note "Extracted slide text (slide 55)"

    Long Short-Term Memory Networks (LSTM)


### Slide 56: Slide 56 {#slide-56}

[![Lecture 7, slide 56](../assets/slides/neural-networks/slide-056.webp)](../assets/slides/neural-networks/slide-056.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 57: Slide 57 {#slide-57}

[![Lecture 7, slide 57](../assets/slides/neural-networks/slide-057.webp)](../assets/slides/neural-networks/slide-057.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 58: Slide 58 {#slide-58}

[![Lecture 7, slide 58](../assets/slides/neural-networks/slide-058.webp)](../assets/slides/neural-networks/slide-058.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 59: Slide 59 {#slide-59}

[![Lecture 7, slide 59](../assets/slides/neural-networks/slide-059.webp)](../assets/slides/neural-networks/slide-059.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 60: Slide 60 {#slide-60}

[![Lecture 7, slide 60](../assets/slides/neural-networks/slide-060.webp)](../assets/slides/neural-networks/slide-060.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 61: Slide 61 {#slide-61}

[![Lecture 7, slide 61](../assets/slides/neural-networks/slide-061.webp)](../assets/slides/neural-networks/slide-061.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 62: Slide 62 {#slide-62}

[![Lecture 7, slide 62](../assets/slides/neural-networks/slide-062.webp)](../assets/slides/neural-networks/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Slide 63 {#slide-63}

[![Lecture 7, slide 63](../assets/slides/neural-networks/slide-063.webp)](../assets/slides/neural-networks/slide-063.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 64: RNN: Example in Python {#slide-64}

[![Lecture 7, slide 64](../assets/slides/neural-networks/slide-064.webp)](../assets/slides/neural-networks/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: LSTM  GRU: Example in Python {#slide-65}

[![Lecture 7, slide 65](../assets/slides/neural-networks/slide-065.webp)](../assets/slides/neural-networks/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

