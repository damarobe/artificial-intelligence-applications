# 09. Convolutional Neural Networks

*Artificial Intelligence Applications — Lecture 9*

![Title slide](../assets/slides/cnn/slide-001.webp)

## Overview

Convolution, feature maps, local receptive fields and weight sharing. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Convolution** in the context of convolutional neural networks.
- Explain or apply **Kernel** in the context of convolutional neural networks.
- Explain or apply **Feature map** in the context of convolutional neural networks.
- Explain or apply **Pooling** in the context of convolutional neural networks.

## Key concepts and cross-references

- [Convolution](../concepts/convolution.md)
- [Kernel](../concepts/kernel.md)
- [Feature map](../concepts/feature-map.md)
- [Pooling](../concepts/pooling.md)

## Related lectures

- [Lecture 7: Artificial Neural Networks](neural-networks.md)
- [Lecture 10: Object Detection & Image Segmentation](image-segmentation.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Convolutional Neural Networks

A lightweight, hands-on tutorial on convolutional neural networks for students: pixels, convolution, filters, stride, padding, pooling and a CNN trained in the browser, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/convolutional-networks/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/convolutional-networks.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/convolutional-networks/index.html" title="Preview of Convolutional Neural Networks interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Backpropagation**](../animations/backpropagation.md) — Follow how errors propagate backward through a network to update its weights. *(Related film; primary placement: Lecture 7.)*
- [**Computer Vision: How AI Sees an Image**](../animations/computer-vision.md) — Explore the progression from pixels to visual features and scene interpretation. *(Related film; primary placement: Lecture 10.)*
- [**Deep Learning**](../animations/deep-learning.md) — Follow how successive network layers create increasingly useful representations. *(Related film; primary placement: Lecture 7.)*
- [**Inside a Convolutional Neural Network**](../animations/inside-cnn.md) — Trace local filters and feature maps through a convolutional network. 

<a class="md-button md-button--primary" href="../../animations/apps/inside-cnn/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Inside a Convolutional Neural Network ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/inside-cnn/index.html" title="Inside a Convolutional Neural Network: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Convolutional Neural Networks laboratory" src="../../interactive/conv/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/conv/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**75 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Neural {#slide-2}

[![Lecture 9, slide 2](../assets/slides/cnn/slide-002.webp)](../assets/slides/cnn/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    Neural
    Networks for
    Images as
    Input Data • Problems with fully-connected networks
    1. Size & Complexity
    • 224x224 RGB image = 150,528 dimensions
    • Hidden layers generally larger than inputs
    • One hidden layer = 150,520x150,528 weights -- 22 billion
    2. Nearby pixels statistically related (textures, edges)
    3. Should be stable under image transformations
    • Translation, rotation, shifting, etc.


### Slide 3: Slide 3 {#slide-3}

[![Lecture 9, slide 3](../assets/slides/cnn/slide-003.webp)](../assets/slides/cnn/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Convolutional Neural Networks (CNNs) {#slide-4}

[![Lecture 9, slide 4](../assets/slides/cnn/slide-004.webp)](../assets/slides/cnn/slide-004.webp)


> **🎞️ Related animation:** [Inside a Convolutional Neural Network](../animations/inside-cnn.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 4)"

    Convolutional Neural Networks (CNNs)
    • Parameters only look at local image patches
    • Share parameters across image
    • Extract image features to create feature maps
    • Final layer is full connected layer to produce output(s)


### Slide 5: Convolution Operation {#slide-5}

[![Lecture 9, slide 5](../assets/slides/cnn/slide-005.webp)](../assets/slides/cnn/slide-005.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 6: 1x1 convolution {#slide-6}

[![Lecture 9, slide 6](../assets/slides/cnn/slide-006.webp)](../assets/slides/cnn/slide-006.webp)

??? note "Extracted slide text (slide 6)"

    1x1 convolution
    • Mixes channels
    • Can change number of channels
    • Equivalent to running same fully connected network at each position


### Slide 7: Convolution in 1D {#slide-7}

[![Lecture 9, slide 7](../assets/slides/cnn/slide-007.webp)](../assets/slides/cnn/slide-007.webp)

??? note "Extracted slide text (slide 7)"

    Convolution* in 1D
    • Input vector x:
    • Output is weighted sum of neighbors:
    • Convolutional kernel or filter:
    Here, kernel size = 3


### Slide 8: 1D Convolution Operation {#slide-8}

[![Lecture 9, slide 8](../assets/slides/cnn/slide-008.webp)](../assets/slides/cnn/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: How 2D Convolution is calculated {#slide-9}

[![Lecture 9, slide 9](../assets/slides/cnn/slide-009.webp)](../assets/slides/cnn/slide-009.webp)

??? note "Extracted slide text (slide 9)"

    How 2D Convolution is calculated?
    • Convolution in 2D
    • Weighted sum over a K x K region
    • K x K weights
    • Adds bias and passes through
    activation function


### Slide 10: 2D Convolution Operation {#slide-10}

[![Lecture 9, slide 10](../assets/slides/cnn/slide-010.webp)](../assets/slides/cnn/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: 2D Convolution vs 3D Convolution {#slide-11}

[![Lecture 9, slide 11](../assets/slides/cnn/slide-011.webp)](../assets/slides/cnn/slide-011.webp)

??? note "Extracted slide text (slide 11)"

    2D Convolution vs 3D Convolution


### Slide 12: 2D Convolution vs 3D Convolution {#slide-12}

[![Lecture 9, slide 12](../assets/slides/cnn/slide-012.webp)](../assets/slides/cnn/slide-012.webp)

??? note "Extracted slide text (slide 12)"

    2D Convolution vs 3D Convolution


### Slide 13: Convolution {#slide-13}

[![Lecture 9, slide 13](../assets/slides/cnn/slide-013.webp)](../assets/slides/cnn/slide-013.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 14: Kernel (Filter) {#slide-14}

[![Lecture 9, slide 14](../assets/slides/cnn/slide-014.webp)](../assets/slides/cnn/slide-014.webp)

??? note "Extracted slide text (slide 14)"

    Kernel (Filter)
    1 ⋅1 + 0 ⋅2 + 1 ⋅3 + 0 ⋅4 + 1 ⋅5 + 1 ⋅6 + 1 ⋅7 + 0 ⋅8 + 1 ⋅9 = 𝟑𝟏


### Slide 15: The Meaning of Kernels {#slide-15}

[![Lecture 9, slide 15](../assets/slides/cnn/slide-015.webp)](../assets/slides/cnn/slide-015.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 16: Channel {#slide-16}

[![Lecture 9, slide 16](../assets/slides/cnn/slide-016.webp)](../assets/slides/cnn/slide-016.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 17: Channels in 2D convolution {#slide-17}

[![Lecture 9, slide 17](../assets/slides/cnn/slide-017.webp)](../assets/slides/cnn/slide-017.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 18: Feature Map {#slide-18}

[![Lecture 9, slide 18](../assets/slides/cnn/slide-018.webp)](../assets/slides/cnn/slide-018.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 19: Slide 19 {#slide-19}

[![Lecture 9, slide 19](../assets/slides/cnn/slide-019.webp)](../assets/slides/cnn/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Bias
    • A value added to the
    feature map to shift the
    activation function,
    enabling the model to
    learn complex patterns.


### Slide 20: Slide 20 {#slide-20}

[![Lecture 9, slide 20](../assets/slides/cnn/slide-020.webp)](../assets/slides/cnn/slide-020.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 21: Example of Receptive Fields at Different Layers {#slide-21}

[![Lecture 9, slide 21](../assets/slides/cnn/slide-021.webp)](../assets/slides/cnn/slide-021.webp)

??? note "Extracted slide text (slide 21)"

    Example of Receptive Fields at Different Layers


### Slide 22: Separable Convolution {#slide-22}

[![Lecture 9, slide 22](../assets/slides/cnn/slide-022.webp)](../assets/slides/cnn/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: Depthwise Convolution {#slide-23}

[![Lecture 9, slide 23](../assets/slides/cnn/slide-023.webp)](../assets/slides/cnn/slide-023.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 24: Groupwise Convolution {#slide-24}

[![Lecture 9, slide 24](../assets/slides/cnn/slide-024.webp)](../assets/slides/cnn/slide-024.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: Slide 25 {#slide-25}

[![Lecture 9, slide 25](../assets/slides/cnn/slide-025.webp)](../assets/slides/cnn/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Convolution layer {#slide-26}

[![Lecture 9, slide 26](../assets/slides/cnn/slide-026.webp)](../assets/slides/cnn/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Slide 27 {#slide-27}

[![Lecture 9, slide 27](../assets/slides/cnn/slide-027.webp)](../assets/slides/cnn/slide-027.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 28: Slide 28 {#slide-28}

[![Lecture 9, slide 28](../assets/slides/cnn/slide-028.webp)](../assets/slides/cnn/slide-028.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 29: Slide 29 {#slide-29}

[![Lecture 9, slide 29](../assets/slides/cnn/slide-029.webp)](../assets/slides/cnn/slide-029.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 30: Slide 30 {#slide-30}

[![Lecture 9, slide 30](../assets/slides/cnn/slide-030.webp)](../assets/slides/cnn/slide-030.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 31: Slide 31 {#slide-31}

[![Lecture 9, slide 31](../assets/slides/cnn/slide-031.webp)](../assets/slides/cnn/slide-031.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 32: Kernel size in convolution layer {#slide-32}

[![Lecture 9, slide 32](../assets/slides/cnn/slide-032.webp)](../assets/slides/cnn/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Kernel size in convolution layer
    • Kernel size = weight a different number of inputs for each output
    • Combine information from a larger area
    • For example, kernel size 5 uses 5 parameters


### Slide 33: Kernel Size {#slide-33}

[![Lecture 9, slide 33](../assets/slides/cnn/slide-033.webp)](../assets/slides/cnn/slide-033.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 34: Slide 34 {#slide-34}

[![Lecture 9, slide 34](../assets/slides/cnn/slide-034.webp)](../assets/slides/cnn/slide-034.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 35: Different strides {#slide-35}

[![Lecture 9, slide 35](../assets/slides/cnn/slide-035.webp)](../assets/slides/cnn/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Different strides
    Stride = 1 Stride = 1, padded Stride = 2, padded


### Slide 36: Padding in convolution layer {#slide-36}

[![Lecture 9, slide 36](../assets/slides/cnn/slide-036.webp)](../assets/slides/cnn/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Padding in convolution layer
    conv2d = nn.LazyConv2d(1, kernel_size=(5, 3), padding=(2, 1))
    conv2d = tf.keras.layers.Conv2D(1, kernel_size=(5, 3), padding='same')


### Slide 37: Padding Mode {#slide-37}

[![Lecture 9, slide 37](../assets/slides/cnn/slide-037.webp)](../assets/slides/cnn/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Padding Mode
    Zero/Same
    Padding
    tf.keras.layers.Conv2D(32, (3, 3), padding='same', activation='relu', input_shape=(28, 28, 1)),


### Slide 38: Padding Mode {#slide-38}

[![Lecture 9, slide 38](../assets/slides/cnn/slide-038.webp)](../assets/slides/cnn/slide-038.webp)

??? note "Extracted slide text (slide 38)"

    Padding Mode
    x_pad = torch.nn.functional.pad(x, pad=(1, 1, 1, 1), mode="reflect")
    # modes: "replicate", "reflect", "circular“


### Slide 39: Slide 39 {#slide-39}

[![Lecture 9, slide 39](../assets/slides/cnn/slide-039.webp)](../assets/slides/cnn/slide-039.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 40: Dilation in convolution {#slide-40}

[![Lecture 9, slide 40](../assets/slides/cnn/slide-040.webp)](../assets/slides/cnn/slide-040.webp)

??? note "Extracted slide text (slide 40)"

    Dilation in convolution
    • Dilated or atrous convolutions =
    intersperse kernel values with zeros
    • Combine information from larger area
    • Fewer parameters


### Slide 41: Dilated convolutions {#slide-41}

[![Lecture 9, slide 41](../assets/slides/cnn/slide-041.webp)](../assets/slides/cnn/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 9, slide 42](../assets/slides/cnn/slide-042.webp)](../assets/slides/cnn/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Slide 43 {#slide-43}

[![Lecture 9, slide 43](../assets/slides/cnn/slide-043.webp)](../assets/slides/cnn/slide-043.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 44: Types of Layers in CNNs {#slide-44}

[![Lecture 9, slide 44](../assets/slides/cnn/slide-044.webp)](../assets/slides/cnn/slide-044.webp)

??? note "Extracted slide text (slide 44)"

    Types of Layers in CNNs
    Typical
    Layer Function Purpose / Role
    Examples
    Uses learnable
    Applies filters (kernels) that
    1. Convolutional Detects local patterns such as edges, kernels (e.g.,
    slide over the input image to
    Layer textures, corners, and shapes. 3×3, 5×5
    compute feature maps.
    filters).
    Applies a non-linear activation Introduces non-linearity, enabling the ReLU, Sigmoid,
    2. Activation Layer function to the output of the network to learn complex patterns Tanh, Leaky
    convolutional layer. and relationships. ReLU, GELU.
    3. Pooling Layer Reduces the spatial Decreases computational complexity, Max Pooling,
    (Subsampling / dimensions (height and width) reduces overfitting, and provides Average
    Downsampling Layer) of feature maps. translation invariance. Pooling.
    Prevents overfitting by reducing Common
    Randomly disables a fraction
    4. Dropout Layer dependency between neurons and dropout rates:
    of neurons during training.
    improving generalization. 0.2–0.5.


### Slide 45: Types of Layers in CNNs {#slide-45}

[![Lecture 9, slide 45](../assets/slides/cnn/slide-045.webp)](../assets/slides/cnn/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    Types of Layers in CNNs
    Layer Function Purpose / Role Typical Examples
    Normalizes layer inputs to
    5. Batch Stabilizes and accelerates training Often applied before
    have zero mean and unit
    Normalization Layer while improving gradient flow. activation functions.
    variance.
    Converts multi-dimensional
    Prepares extracted features for fully No learnable
    6. Flatten Layer feature maps into a one-
    connected layers. parameters.
    dimensional vector.
    Performs high-level reasoning and Commonly used near
    7. Fully Connected Connects every input neuron
    decision-making using extracted the end of CNN
    (Dense) Layer to every output neuron.
    features. architectures.
    Softmax (multi-class
    Generates class probabilities or classification),
    Produces the final prediction
    8. Output Layer regression outputs depending on Sigmoid (binary
    or output values.
    the task. classification), Linear
    (regression).


### Slide 46: Slide 46 {#slide-46}

[![Lecture 9, slide 46](../assets/slides/cnn/slide-046.webp)](../assets/slides/cnn/slide-046.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 47: Activation function {#slide-47}

[![Lecture 9, slide 47](../assets/slides/cnn/slide-047.webp)](../assets/slides/cnn/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    Activation function
    • Definition:
    • Non-linear function to help the network
    to learn more complex relationships.
    • Activation Functions:
    • ReLU (Rectified Linear Unit)
    • Sigmoid
    • Thanh (hyperbolic tangent)
    • Role:
    • Adds nonlinearity after of each layer,
    allowing for the model to learn and to adapt
    for more complex data for models.


### Slide 48: Slide 48 {#slide-48}

[![Lecture 9, slide 48](../assets/slides/cnn/slide-048.webp)](../assets/slides/cnn/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Slide 49 {#slide-49}

[![Lecture 9, slide 49](../assets/slides/cnn/slide-049.webp)](../assets/slides/cnn/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: Downsampling: reducing the resolution {#slide-50}

[![Lecture 9, slide 50](../assets/slides/cnn/slide-050.webp)](../assets/slides/cnn/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    Downsampling: reducing the resolution
    Sample every other position Max pooling (partial Mean pooling
    (equivalent to stride two) invariance to translation)
    x = torch.nn.AvgPool2d(kernel_size=2, stride=2)(x)
    x = torch.nn.MaxPool2d(kernel_size=2, stride=2)(x)


### Slide 51: Pooling Types {#slide-51}

[![Lecture 9, slide 51](../assets/slides/cnn/slide-051.webp)](../assets/slides/cnn/slide-051.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 52: Slide 52 {#slide-52}

[![Lecture 9, slide 52](../assets/slides/cnn/slide-052.webp)](../assets/slides/cnn/slide-052.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 53: Upsampling: increasing the feature map {#slide-53}

[![Lecture 9, slide 53](../assets/slides/cnn/slide-053.webp)](../assets/slides/cnn/slide-053.webp)

??? note "Extracted slide text (slide 53)"

    Upsampling: increasing the feature map
    Duplicate Max-upsampling


### Slide 54: Slide 54 {#slide-54}

[![Lecture 9, slide 54](../assets/slides/cnn/slide-054.webp)](../assets/slides/cnn/slide-054.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 55: Slide 55 {#slide-55}

[![Lecture 9, slide 55](../assets/slides/cnn/slide-055.webp)](../assets/slides/cnn/slide-055.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 56: Dropout layer {#slide-56}

[![Lecture 9, slide 56](../assets/slides/cnn/slide-056.webp)](../assets/slides/cnn/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    Dropout layer
    What?
    • Method to reduce retraining in neurons in
    networks.
    • How?:
    • Randomly "turns off" the neurons
    Dropout coefficient: probability of each
    neuron to be turned off in training iteration.
    x = torch.nn.Dropout(p=0.5)(x)


### Slide 57: Batch Normalization {#slide-57}

[![Lecture 9, slide 57](../assets/slides/cnn/slide-057.webp)](../assets/slides/cnn/slide-057.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 58: Slide 58 {#slide-58}

[![Lecture 9, slide 58](../assets/slides/cnn/slide-058.webp)](../assets/slides/cnn/slide-058.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 59: Slide 59 {#slide-59}

[![Lecture 9, slide 59](../assets/slides/cnn/slide-059.webp)](../assets/slides/cnn/slide-059.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 60: Fully Connected Layer {#slide-60}

[![Lecture 9, slide 60](../assets/slides/cnn/slide-060.webp)](../assets/slides/cnn/slide-060.webp)

??? note "Extracted slide text (slide 60)"

    Fully Connected Layer
    x = torch.nn.Linear(in_features=512, out_features=128)(x)


### Slide 61: Slide 61 {#slide-61}

[![Lecture 9, slide 61](../assets/slides/cnn/slide-061.webp)](../assets/slides/cnn/slide-061.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 62: Slide 62 {#slide-62}

[![Lecture 9, slide 62](../assets/slides/cnn/slide-062.webp)](../assets/slides/cnn/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Slide 63 {#slide-63}

[![Lecture 9, slide 63](../assets/slides/cnn/slide-063.webp)](../assets/slides/cnn/slide-063.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 64: Slide 64 {#slide-64}

[![Lecture 9, slide 64](../assets/slides/cnn/slide-064.webp)](../assets/slides/cnn/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Slide 65 {#slide-65}

[![Lecture 9, slide 65](../assets/slides/cnn/slide-065.webp)](../assets/slides/cnn/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 66: Slide 66 {#slide-66}

[![Lecture 9, slide 66](../assets/slides/cnn/slide-066.webp)](../assets/slides/cnn/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Weight Initialization {#slide-67}

[![Lecture 9, slide 67](../assets/slides/cnn/slide-067.webp)](../assets/slides/cnn/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 68: Slide 68 {#slide-68}

[![Lecture 9, slide 68](../assets/slides/cnn/slide-068.webp)](../assets/slides/cnn/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 69: Slide 69 {#slide-69}

[![Lecture 9, slide 69](../assets/slides/cnn/slide-069.webp)](../assets/slides/cnn/slide-069.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 70: Slide 70 {#slide-70}

[![Lecture 9, slide 70](../assets/slides/cnn/slide-070.webp)](../assets/slides/cnn/slide-070.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 71: Transfer {#slide-71}

[![Lecture 9, slide 71](../assets/slides/cnn/slide-071.webp)](../assets/slides/cnn/slide-071.webp)

??? note "Extracted slide text (slide 71)"

    Transfer
    Learning
    1.Definition:
    • Model that was trained in one task is used as a starting point for another related task.
    2.How it works:
    • Retraining: A trained model is retrained on a different dataset.
    • Adaptation: Model weights are modified to perform better for a new task
    3.Usage:
    • Image classification, text analysis, voice recognition, and more.
    4.Advantages and disadvantages:
    • Advantages: Faster learning, requires less data, better performance in new tasks
    • Disadvantages: May not work if tasks are very different.


### Slide 72: Slide 72 {#slide-72}

[![Lecture 9, slide 72](../assets/slides/cnn/slide-072.webp)](../assets/slides/cnn/slide-072.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 73: Finetuning {#slide-73}

[![Lecture 9, slide 73](../assets/slides/cnn/slide-073.webp)](../assets/slides/cnn/slide-073.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 74: Slide 74 {#slide-74}

[![Lecture 9, slide 74](../assets/slides/cnn/slide-074.webp)](../assets/slides/cnn/slide-074.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 75: Slide 75 {#slide-75}

[![Lecture 9, slide 75](../assets/slides/cnn/slide-075.webp)](../assets/slides/cnn/slide-075.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

