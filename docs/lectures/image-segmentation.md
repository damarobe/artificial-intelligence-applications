# 10. Object Detection & Image Segmentation

*Artificial Intelligence Applications — Lecture 10*

![Title slide](../assets/slides/image-segmentation/slide-001.webp)

## Overview

Semantic/pixel-wise image analysis, segmentation approaches and metrics. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Image segmentation** in the context of object detection & image segmentation.
- Explain or apply **Intersection over Union** in the context of object detection & image segmentation.
- Explain or apply **Dice coefficient** in the context of object detection & image segmentation.
- Explain or apply **Object detection** in the context of object detection & image segmentation.

## Key concepts and cross-references

- [Image segmentation](../concepts/image-segmentation.md)
- [Intersection over Union](../concepts/iou.md)
- [Dice coefficient](../concepts/dice.md)
- [Object detection](../concepts/object-detection.md)

## Related lectures

- [Lecture 9: Convolutional Neural Networks](cnn.md)
- [Lecture 3: Feature Engineering](feature-engineering.md)
- [Lecture 11: AI Explainability](explainability.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Image Segmentation

A lightweight, hands-on tutorial on image segmentation for students: thresholding and Otsu, region growing, k-means colour clustering, morphology and counting, pixel classifiers, U-Net, IoU and Dice, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/image-segmentation/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/image-segmentation.md)

<small>Approximately 35 minutes · 8 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/image-segmentation/index.html" title="Preview of Image Segmentation interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Computer Vision: How AI Sees an Image**](../animations/computer-vision.md) — Explore the progression from pixels to visual features and scene interpretation. 
- [**Inside a Convolutional Neural Network**](../animations/inside-cnn.md) — Trace local filters and feature maps through a convolutional network. *(Related film; primary placement: Lecture 9.)*

<a class="md-button md-button--primary" href="../../animations/apps/computer-vision/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Computer Vision: How AI Sees an Image ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/computer-vision/index.html" title="Computer Vision: How AI Sees an Image: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Object Detection & Image Segmentation laboratory" src="../../interactive/conv/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/conv/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**76 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Contents {#slide-2}

[![Lecture 10, slide 2](../assets/slides/image-segmentation/slide-002.webp)](../assets/slides/image-segmentation/slide-002.webp)

??? note "Extracted slide text (slide 2)"

    Contents
    I. What is Image Segmentation?
    II. Types of Image Segmentation
    III. Challenges in Image Segmentation
    IV. Evaluation Metrics
    V. Advanced Techniques
    VI. Practical Applications


### Slide 3: Definition and {#slide-3}

[![Lecture 10, slide 3](../assets/slides/image-segmentation/slide-003.webp)](../assets/slides/image-segmentation/slide-003.webp)


> **🎞️ Related animation:** [Computer Vision: How AI Sees an Image](../animations/computer-vision.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 3)"

    Definition and
    Objective
    • Definition: Process of partitioning a digital
    image into multiple segments (sets of
    pixels, image objects or regions) to simplify
    its representation into something more
    meaningful and easier to analyze.
    • Objective: To make images more navigable
    and to isolate objects and boundaries by
    labeling every pixel in an image such that
    pixels with the same label share certain
    visual characteristics.
    • Motivation: a deeper understanding of the
    scene depicted in an image


### Slide 4: Slide 4 {#slide-4}

[![Lecture 10, slide 4](../assets/slides/image-segmentation/slide-004.webp)](../assets/slides/image-segmentation/slide-004.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 5: Role of image {#slide-5}

[![Lecture 10, slide 5](../assets/slides/image-segmentation/slide-005.webp)](../assets/slides/image-segmentation/slide-005.webp)

??? note "Extracted slide text (slide 5)"

    Role of image
    segmentation in AI
    • Allow computers to recognize, interpret, and
    process visual data just like humans.
    • A structured way to train machine learning models
    on image data to learn from visual inputs.
    • Helps in identifying patterns (e.g., shapes,
    textures) within images
    • Critical for various AI applications such as facial
    recognition and handwriting analysis.
    • Also used in robotics for tasks like navigation,
    obstacle avoidance, and interaction with objects.


### Slide 6: Slide 6 {#slide-6}

[![Lecture 10, slide 6](../assets/slides/image-segmentation/slide-006.webp)](../assets/slides/image-segmentation/slide-006.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 7: Slide 7 {#slide-7}

[![Lecture 10, slide 7](../assets/slides/image-segmentation/slide-007.webp)](../assets/slides/image-segmentation/slide-007.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 8: Slide 8 {#slide-8}

[![Lecture 10, slide 8](../assets/slides/image-segmentation/slide-008.webp)](../assets/slides/image-segmentation/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: Pixel Similarity {#slide-9}

[![Lecture 10, slide 9](../assets/slides/image-segmentation/slide-009.webp)](../assets/slides/image-segmentation/slide-009.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 10: Semantic {#slide-10}

[![Lecture 10, slide 10](../assets/slides/image-segmentation/slide-010.webp)](../assets/slides/image-segmentation/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: Semantic {#slide-11}

[![Lecture 10, slide 11](../assets/slides/image-segmentation/slide-011.webp)](../assets/slides/image-segmentation/slide-011.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 12: Object Boundary in Images {#slide-12}

[![Lecture 10, slide 12](../assets/slides/image-segmentation/slide-012.webp)](../assets/slides/image-segmentation/slide-012.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 13: Bounding box {#slide-13}

[![Lecture 10, slide 13](../assets/slides/image-segmentation/slide-013.webp)](../assets/slides/image-segmentation/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    Bounding box
    • Rectangular box used to define the position
    and scale of an object within an image.
    • Reducing Complexity: limit the region of
    interest to a smaller part of the image, making
    it computationally less intensive to process.
    • Enhancing Accuracy: focusing on a smaller
    area where the object is known to exist,
    segmentation algorithms can perform more
    accurately.


### Slide 14: Image Segment {#slide-14}

[![Lecture 10, slide 14](../assets/slides/image-segmentation/slide-014.webp)](../assets/slides/image-segmentation/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Oversegmentation and {#slide-15}

[![Lecture 10, slide 15](../assets/slides/image-segmentation/slide-015.webp)](../assets/slides/image-segmentation/slide-015.webp)

??? note "Extracted slide text (slide 15)"

    Oversegmentation and
    Undersegmentation
    • Oversegmentation
    • Occurs when an image is divided into too many small segments.
    • Algorithm is too sensitive to minor pixel variations like noise or subtle
    textures.
    • Results in excessive detail that may fragment objects that should be
    one unit.
    • Complicate object recognition or tracking by increasing computational
    load.


### Slide 16: Oversegmentation and {#slide-16}

[![Lecture 10, slide 16](../assets/slides/image-segmentation/slide-016.webp)](../assets/slides/image-segmentation/slide-016.webp)

??? note "Extracted slide text (slide 16)"

    Oversegmentation and
    Undersegmentation
    • Undersegmentation
    • Happens when an image has too few segments, merging distinct
    objects into one.
    • Algorithm not being sensitive enough to detect differences between
    adjacent regions.
    • Causes loss of critical details and inaccuracies in tasks requiring precise
    localization.
    • Undermine effectiveness of applications such as medical diagnosis or
    automated systems.


### Slide 17: Labelling {#slide-17}

[![Lecture 10, slide 17](../assets/slides/image-segmentation/slide-017.webp)](../assets/slides/image-segmentation/slide-017.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 18: The goals of segmentation {#slide-18}

[![Lecture 10, slide 18](../assets/slides/image-segmentation/slide-018.webp)](../assets/slides/image-segmentation/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    The goals of segmentation
    image segmentation
    Separate image into
    coherent “objects”
    Group together similar-
    looking pixels for
    efficiency of further
    processing


### Slide 19: Image Segmentation Workflow {#slide-19}

[![Lecture 10, slide 19](../assets/slides/image-segmentation/slide-019.webp)](../assets/slides/image-segmentation/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Image Segmentation Workflow
    • Multivariate binary classification problem (many outputs, two discrete classes)
    • Convolutional encoder-decoder network


### Slide 20: Image segmentation mask {#slide-20}

[![Lecture 10, slide 20](../assets/slides/image-segmentation/slide-020.webp)](../assets/slides/image-segmentation/slide-020.webp)

??? note "Extracted slide text (slide 20)"

    Image segmentation mask
    • Differentiate between binary masks (two values for object
    and background) and multi-class masks (unique values for
    each category).
    • Provide precise shape and boundary definition for objects,
    unlike bounding boxes.
    • Offer pixel-level classification, assigning a category to each
    individual pixel.
    • Essential for instance segmentation to distinguish between
    multiple instances of the same class.
    • Serve as ground truth labels in training machine learning
    models for segmentation tasks.
    • Commonly visualized in color to facilitate interpretation of
    segmentation results.


### Slide 21: Types of Image {#slide-21}

[![Lecture 10, slide 21](../assets/slides/image-segmentation/slide-021.webp)](../assets/slides/image-segmentation/slide-021.webp)

??? note "Extracted slide text (slide 21)"

    Types of Image
    Segmentation
    Semantic Segmentation:
    • Classifies each pixel in an image into predefined categories.
    • Groups together all pixels that belong to the same object class.
    • Does not differentiate between different objects of the same class.
    Instance Segmentation:
    • Identifies each individual instance of each object class in the image.
    • Not only labels the class of each pixel but also distinguishes between
    separate objects.
    Panoptic Segmentation:
    • Combines the concepts of semantic and instance segmentation.
    • Assigns each pixel a class label and differentiates individual objects.
    • Aims for complete scene understanding in the image.


### Slide 22: Slide 22 {#slide-22}

[![Lecture 10, slide 22](../assets/slides/image-segmentation/slide-022.webp)](../assets/slides/image-segmentation/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: Slide 23 {#slide-23}

[![Lecture 10, slide 23](../assets/slides/image-segmentation/slide-023.webp)](../assets/slides/image-segmentation/slide-023.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 24: Slide 24 {#slide-24}

[![Lecture 10, slide 24](../assets/slides/image-segmentation/slide-024.webp)](../assets/slides/image-segmentation/slide-024.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: Slide 25 {#slide-25}

[![Lecture 10, slide 25](../assets/slides/image-segmentation/slide-025.webp)](../assets/slides/image-segmentation/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Slide 26 {#slide-26}

[![Lecture 10, slide 26](../assets/slides/image-segmentation/slide-026.webp)](../assets/slides/image-segmentation/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Techniques of Image Segmentation {#slide-27}

[![Lecture 10, slide 27](../assets/slides/image-segmentation/slide-027.webp)](../assets/slides/image-segmentation/slide-027.webp)

??? note "Extracted slide text (slide 27)"

    Techniques of Image Segmentation
    • Classical Computer Vision methods (not AI)
    • Thresholding Techniques
    • Edge-Based Segmentation
    • Region-Based Segmentation
    • Clustering Methods (K-means, Hierarchical)
    • Deep Learning Approaches
    • Convolutional Neural Networks (CNNs)
    • Fully Convolutional Networks (FCNs)
    • U-Net and Variants


### Slide 28: Clustering Methods for Image Segmentation {#slide-28}

[![Lecture 10, slide 28](../assets/slides/image-segmentation/slide-028.webp)](../assets/slides/image-segmentation/slide-028.webp)

??? note "Extracted slide text (slide 28)"

    Clustering Methods for Image Segmentation
    • Grouping Based on Similarity: Clustering involves grouping
    pixels into clusters based on similarity in their features such
    as color, intensity, or texture.
    • Feature Space Analysis: Pixels are considered as points in a
    high-dimensional feature space. Clustering algorithms
    partition this space into clusters where each cluster
    corresponds to a segment in the image.
    • Unsupervised Learning: Most clustering algorithms do not
    require prior labels to determine the grouping of pixels.
    • K-means Clustering: Assigns pixels to the nearest cluster
    center and iteratively updates the centers based on the
    mean of the pixels in each cluster until convergence.


### Slide 29: Feature {#slide-29}

[![Lecture 10, slide 29](../assets/slides/image-segmentation/slide-029.webp)](../assets/slides/image-segmentation/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    Feature
    Quantization
    • Simplifies complex image data for easier processing
    • Reduces continuous range of pixel values to finite
    "bins"
    • Each bin represents a cluster of similar values
    • Approximates pixel values within a bin to a single value
    • Facilitates image segmentation by reducing value
    complexity
    • Enables faster and more efficient image processing
    • Retains essential structure while discarding minute
    details


### Slide 30: Segmentation as clustering {#slide-30}

[![Lecture 10, slide 30](../assets/slides/image-segmentation/slide-030.webp)](../assets/slides/image-segmentation/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    Segmentation as clustering
    Depending on what we choose as the feature space, we
    can group pixels in different ways.
    Grouping pixels based
    on intensity similarity
    Feature space: intensity value (1-d)


### Slide 31: Slide 31 {#slide-31}

[![Lecture 10, slide 31](../assets/slides/image-segmentation/slide-031.webp)](../assets/slides/image-segmentation/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    K=2
    K=3
    Quantization of the feature space;
    segmentation label map
    img_as_col = double(im(:));
    cluster_membs = kmeans(img_as_col, K);
    labelim = zeros(size(im));
    for i=1:k
    inds = find(cluster_membs==i);
    meanval = mean(img_as_column(inds));
    labelim(inds) = meanval;
    end


### Slide 32: Segmentation as clustering {#slide-32}

[![Lecture 10, slide 32](../assets/slides/image-segmentation/slide-032.webp)](../assets/slides/image-segmentation/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Segmentation as clustering
    Depending on what we choose as the feature space, we
    can group pixels in different ways.
    R=255
    Grouping pixels based G=200
    on color similarity B=250
    B
    R=245
    G G=220
    B=248
    R=15 R=3
    G=189 G=12 R B=2 B=2
    Feature space: color value (3-d)


### Slide 33: Segmentation as clustering {#slide-33}

[![Lecture 10, slide 33](../assets/slides/image-segmentation/slide-033.webp)](../assets/slides/image-segmentation/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Segmentation as clustering
    Depending on what we choose as the feature space, we
    can group pixels in different ways.
    Grouping pixels based on
    intensity+position similarity
    Intensity
    Y
    Both regions are black, but if we X
    also include position (x,y), then
    we could group the two into
    distinct segments; way to encode
    both similarity & proximity.


### Slide 34: Image Segmentation Example using kmeans {#slide-34}

[![Lecture 10, slide 34](../assets/slides/image-segmentation/slide-034.webp)](../assets/slides/image-segmentation/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Image Segmentation Example using kmeans


### Slide 35: Image Segmentation using K-Means Clustering {#slide-35}

[![Lecture 10, slide 35](../assets/slides/image-segmentation/slide-035.webp)](../assets/slides/image-segmentation/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Image Segmentation using K-Means Clustering
    Clustering Partitioning
    Dominant Colors
    Original Segmented
    Image Image


### Slide 36: Deep Learning {#slide-36}

[![Lecture 10, slide 36](../assets/slides/image-segmentation/slide-036.webp)](../assets/slides/image-segmentation/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Deep Learning
    Approaches
    • Fully Convolutional Networks (FCNs):
    • Adapt conventional CNNs for pixel-wise prediction, making them suitable for
    semantic segmentation.
    • Replace fully connected layers with convolutional layers to output spatial maps
    instead of classification scores.
    • Can take input of any size and produce correspondingly-sized output.
    • U-Net and Variants:
    • A symmetric encoder-decoder structure with skip connections, enhancing flow of
    information through network.


### Slide 37: Deep Learning {#slide-37}

[![Lecture 10, slide 37](../assets/slides/image-segmentation/slide-037.webp)](../assets/slides/image-segmentation/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Deep Learning
    Approaches
    • Mask R-CNN for Instance Segmentation:
    • Extension of Faster R-CNN for predicting segmentation masks on each Region of
    Interest (RoI), combining object detection with precise pixel-level segmentation.
    • DeepLab (Deep Labeling for Semantic Image Segmentation):
    • Employs atrous (dilated) convolutions to capture multi-scale context by adjusting
    the field-of-view.
    • Utilizes the atrous spatial pyramid pooling (ASPP) to robustly segment objects at
    multiple scales.


### Slide 38: Fully Convolutional Networks (FCNs) {#slide-38}

[![Lecture 10, slide 38](../assets/slides/image-segmentation/slide-038.webp)](../assets/slides/image-segmentation/slide-038.webp)

??? note "Extracted slide text (slide 38)"

    Fully Convolutional Networks (FCNs)
    • Adapted from CNNs for pixel-wise spatial prediction tasks.
    • Replace fully connected layers with convolutional layers to
    maintain spatial dimensions.
    • Output 2D segmentation maps
    • Use convolutional layers to extract features at multiple levels:
    • Early layers detect simple features like edges and
    textures.
    • Deeper layers identify complex patterns and features.
    • Has up-sampling/deconvolutional layers to reconstruct a
    detailed output map from extracted features.
    • Generate full-resolution segmentation, labeling each pixel with
    a class from the learned dataset.


### Slide 39: Typical Fully Convolution Network (FCN) {#slide-39}

[![Lecture 10, slide 39](../assets/slides/image-segmentation/slide-039.webp)](../assets/slides/image-segmentation/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    Typical Fully Convolution Network (FCN)
    architecture for image segmentation


### Slide 40: Convolutional Encoder-Decoder {#slide-40}

[![Lecture 10, slide 40](../assets/slides/image-segmentation/slide-040.webp)](../assets/slides/image-segmentation/slide-040.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 41: Mask R-CNN for Instance {#slide-41}

[![Lecture 10, slide 41](../assets/slides/image-segmentation/slide-041.webp)](../assets/slides/image-segmentation/slide-041.webp)

??? note "Extracted slide text (slide 41)"

    Mask R-CNN for Instance
    Segmentation
    • Utilizes CNN for initial feature extraction from the input image.
    • Incorporates a Region Proposal Network (RPN) to identify object
    proposals with associated scores.
    • Applies RoI Align to perfectly align the extracted features with
    the input, using bilinear interpolation.
    • Features two parallel prediction branches:
    • A classification branch to identify object within each region.
    • A bounding box regression branch to refine location and
    size of each proposal.
    • Adds a third branch for mask prediction, generating a pixel-level
    mask for each region of interest (RoI).
    • Combines predictions from all branches to produce final
    segmentation with classified objects, their precise locations, and
    segmentation masks.


### Slide 42: U-Net and Variants {#slide-42}

[![Lecture 10, slide 42](../assets/slides/image-segmentation/slide-042.webp)](../assets/slides/image-segmentation/slide-042.webp)

??? note "Extracted slide text (slide 42)"

    U-Net and Variants
    • Encoder: Extracts deep semantic features
    by progressively downsampling the input.
    • Decoder: Reconstructs spatial details and
    upscales the feature maps.
    • Skip Connections: Pass high-resolution
    features from encoder to decoder for
    precise localization.


### Slide 43: U-Net and {#slide-43}

[![Lecture 10, slide 43](../assets/slides/image-segmentation/slide-043.webp)](../assets/slides/image-segmentation/slide-043.webp)

??? note "Extracted slide text (slide 43)"

    U-Net and
    Variants
    Contracting Path (Left Side):
    • Similar to a typical CNN
    • Composed of repeated application of two
    3x3 convolutions (unpadded convolutions),
    each followed by a rectified linear unit
    (ReLU) and a 2x2 max pooling operation
    with stride 2 for downsampling.
    • At each downsampling step, the network
    doubles the number of feature channels.
    • Responsible for capturing the context of
    image, allowing the network to understand
    what is present in the image


### Slide 44: U-Net and {#slide-44}

[![Lecture 10, slide 44](../assets/slides/image-segmentation/slide-044.webp)](../assets/slides/image-segmentation/slide-044.webp)

??? note "Extracted slide text (slide 44)"

    U-Net and
    Variants
    Bottleneck (Bottom):
    • Between the contracting and
    expanding paths.
    • Has two 3x3 convolutions with ReLU
    activation functions, but without any
    max pooling,
    • Allows the network to process the
    information gathered from the
    contracting path.


### Slide 45: U-Net and {#slide-45}

[![Lecture 10, slide 45](../assets/slides/image-segmentation/slide-045.webp)](../assets/slides/image-segmentation/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    U-Net and
    Variants
    Expanding Path (Right Side):
    • Sequence of up-convolutions (2x2
    convolutional up-sampling) and
    concatenation with the cropped feature
    map from the contracting path.
    • Following each up-convolution, there
    are two 3x3 convolutions, each followed
    by a ReLU.
    • Allow the network to localize, i.e., refine
    the segmentation with precise
    localization.


### Slide 46: U-Net and {#slide-46}

[![Lecture 10, slide 46](../assets/slides/image-segmentation/slide-046.webp)](../assets/slides/image-segmentation/slide-046.webp)

??? note "Extracted slide text (slide 46)"

    U-Net and
    Variants
    Skip Connections (Gray Arrows):
    • Between layers of equal resolution in
    the contracting path and the
    expanding path.
    • Allow the network to propagate
    context information to higher
    resolution layers, which helps in
    precise localization.


### Slide 47: U-Net and {#slide-47}

[![Lecture 10, slide 47](../assets/slides/image-segmentation/slide-047.webp)](../assets/slides/image-segmentation/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    U-Net and
    Variants
    Final Layer:
    • 1x1 convolution maps the feature
    vectors to the desired number of
    classes for the segmentation task.
    Output:
    • A segmentation map that categorizes
    each pixel in image into a class,
    indicating the object that the pixel
    belongs to.


### Slide 48: Example: U- {#slide-48}

[![Lecture 10, slide 48](../assets/slides/image-segmentation/slide-048.webp)](../assets/slides/image-segmentation/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Slide 49 {#slide-49}

[![Lecture 10, slide 49](../assets/slides/image-segmentation/slide-049.webp)](../assets/slides/image-segmentation/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: Transformers {#slide-50}

[![Lecture 10, slide 50](../assets/slides/image-segmentation/slide-050.webp)](../assets/slides/image-segmentation/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    Transformers
    1.Definition:
    • An architecture for dealing with sequence data using
    attention mechanisms.
    2.How it works:
    • Use "attention" mechanisms to determine which
    elements in a sequence need the most attention.
    • Model can work on all inputs simultaneously, resulting in
    faster training and more efficient data processing.
    3.Usage:
    • Text /generation, question and answer systems.
    • Any task that deals with long sequence dependencies.
    4.Advantages and disadvantages:
    • Advantages: High efficiency with long sequence
    dependencies, fast learning, flexibility.
    • Disadvantages: Complexity, high demand for calculations


### Slide 51: Vision Transformers: Segmenter {#slide-51}

[![Lecture 10, slide 51](../assets/slides/image-segmentation/slide-051.webp)](../assets/slides/image-segmentation/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    Vision Transformers: Segmenter
    • Has encoder-decoder structure to
    extract features and generate pixel-
    precise segmentation maps.
    • To handle high computational cost, the
    image is divided into patches and
    processed through L transformer blocks.
    • Sequence of patch encodings is decoded
    by a Mask-Transformer into feature
    maps, which are up-sampled to form
    final segmentation maps.


### Slide 52: Vision Transformers: Segmenter {#slide-52}

[![Lecture 10, slide 52](../assets/slides/image-segmentation/slide-052.webp)](../assets/slides/image-segmentation/slide-052.webp)

??? note "Extracted slide text (slide 52)"

    Vision Transformers: Segmenter
    Patch Embedding:
    • The image is divided into
    patches.
    • Each patch is flattened and
    projected into an
    embedding space
    • Positional embeddings are
    added to retain positional
    information of each patch.


### Slide 53: Vision Transformers: Segmenter {#slide-53}

[![Lecture 10, slide 53](../assets/slides/image-segmentation/slide-053.webp)](../assets/slides/image-segmentation/slide-053.webp)

??? note "Extracted slide text (slide 53)"

    Vision Transformers: Segmenter
    Transformer Encoder:
    • Embedded patches as a
    sequence pass through
    transformer encoder
    layers.
    • Apply self-attention,
    allowing model to consider
    full image when processing
    each patch, thus capturing
    global context.


### Slide 54: Vision Transformers: Segmenter {#slide-54}

[![Lecture 10, slide 54](../assets/slides/image-segmentation/slide-054.webp)](../assets/slides/image-segmentation/slide-054.webp)

??? note "Extracted slide text (slide 54)"

    Vision Transformers: Segmenter
    Mask Transformer:
    • Decodes the sequence of
    patch encodings and learns
    to generate class masks.
    • Each class mask corresponds
    to a different category that
    the model aims to identify
    within image.


### Slide 55: Vision Transformers: Segmenter {#slide-55}

[![Lecture 10, slide 55](../assets/slides/image-segmentation/slide-055.webp)](../assets/slides/image-segmentation/slide-055.webp)

??? note "Extracted slide text (slide 55)"

    Vision Transformers: Segmenter
    Scalar Product:
    • Class masks are multiplied
    with the output of the
    transformer encoder to
    weigh the importance of
    each patch for a given class.


### Slide 56: Vision Transformers: Segmenter {#slide-56}

[![Lecture 10, slide 56](../assets/slides/image-segmentation/slide-056.webp)](../assets/slides/image-segmentation/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    Vision Transformers: Segmenter
    Class Masks:
    • Outputs from the
    Mask Transformer that
    correspond to each
    category the model is
    trying to segment.
    • Each mask is a
    prediction of where
    each class is in image.


### Slide 57: Vision Transformers: Segmenter {#slide-57}

[![Lecture 10, slide 57](../assets/slides/image-segmentation/slide-057.webp)](../assets/slides/image-segmentation/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    Vision Transformers: Segmenter
    Upsample and Assemble:
    • The weighted patch
    encodings are
    upsampled back to the
    original image resolution
    to produce complete
    segmentation maps.


### Slide 58: Vision Transformers: Segmenter {#slide-58}

[![Lecture 10, slide 58](../assets/slides/image-segmentation/slide-058.webp)](../assets/slides/image-segmentation/slide-058.webp)

??? note "Extracted slide text (slide 58)"

    Vision Transformers: Segmenter
    Segmentation Map:
    • A full-resolution
    segmentation map where
    each pixel is assigned a
    class based on highest
    weight from class masks.
    • Represents the segmented
    areas corresponding to
    different categories within
    the original image.


### Slide 59: Segmentation {#slide-59}

[![Lecture 10, slide 59](../assets/slides/image-segmentation/slide-059.webp)](../assets/slides/image-segmentation/slide-059.webp)

??? note "Extracted slide text (slide 59)"

    Segmentation
    Evaluation Metrics
    Intersection over Union (IoU)
    • Measures the overlap between the predicted
    segmentation and the ground truth.
    • IoU score ranges from 0 to 1, where 1 indicates
    perfect overlap and 0 means no overlap.
    • Robustness against class imbalance and focus
    on the shape accuracy of the segmentation.
    • Bad in case of variations in the size of the
    segmented objects—small inaccuracies in large
    objects may be crucial in application.


### Slide 60: Evaluation Metrics {#slide-60}

[![Lecture 10, slide 60](../assets/slides/image-segmentation/slide-060.webp)](../assets/slides/image-segmentation/slide-060.webp)

??? note "Extracted slide text (slide 60)"

    Evaluation Metrics
    Mean IoU
    • Calculated by averaging the IoU scores over all classes.
    • Considers all classes equally, which is useful when there
    are multiple classes in a segmentation task.
    • Can give a more balanced view of model's performance,
    especially when class imbalances are present.
    Pixel Accuracy
    • Measuring the proportion of correctly classified pixels.
    • Bad for datasets with imbalanced classes.
    • Don’t account for the true positives in the segmentation


### Slide 61: Practical Applications of {#slide-61}

[![Lecture 10, slide 61](../assets/slides/image-segmentation/slide-061.webp)](../assets/slides/image-segmentation/slide-061.webp)

??? note "Extracted slide text (slide 61)"

    Practical Applications of
    Image Segmentation
    • Medical Imaging (Tumor Detection, Organ Segmentation)
    • Autonomous Vehicles (Road and Obstacle Detection)
    • Agricultural Automation (Crop and Weed Segmentation)
    • Industrial Quality Control
    • Fashion
    • Pose Estimation
    • Satellite Image Analysis (Land Cover Classification)


### Slide 62: Slide 62 {#slide-62}

[![Lecture 10, slide 62](../assets/slides/image-segmentation/slide-062.webp)](../assets/slides/image-segmentation/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Applications for {#slide-63}

[![Lecture 10, slide 63](../assets/slides/image-segmentation/slide-063.webp)](../assets/slides/image-segmentation/slide-063.webp)

??? note "Extracted slide text (slide 63)"

    Applications for
    Medical Imaging
    • Early Diagnosis: By accurately segmenting images to identify tumors,
    clinicians can diagnose cancer in its early stages, which is essential for a
    favorable prognosis.
    • Treatment Planning: Precise tumor segmentation allows for better
    planning of surgical interventions, radiation therapy, and assessing the
    appropriate chemotherapy dosages.
    • Localization: Image segmentation helps in determining the exact location
    of a tumor, which is critical for surgical planning and targeted therapies.
    • Differentiation: Distinguishing between benign and malignant tumors
    based on their segmented shape and texture characteristics can aid in
    patient management decisions.


### Slide 64: Slide 64 {#slide-64}

[![Lecture 10, slide 64](../assets/slides/image-segmentation/slide-064.webp)](../assets/slides/image-segmentation/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Road Detection: {#slide-65}

[![Lecture 10, slide 65](../assets/slides/image-segmentation/slide-065.webp)](../assets/slides/image-segmentation/slide-065.webp)

??? note "Extracted slide text (slide 65)"

    Road Detection:
    • Helps in identifying drivable areas by distinguishing
    roads from sidewalks, grass, and other surfaces.
    • Lane detection and keeping the AV within its lane,
    • Understanding road boundaries when lane markings are
    absent or unclear.Application for
    Obstacle Detection:
    Autonomous • Recognize and localize obstacles such as other vehicles,
    pedestrians, animals, debris, and any other object thatVehicles could pose a potential hazard.


### Slide 66: Image Captioning {#slide-66}

[![Lecture 10, slide 66](../assets/slides/image-segmentation/slide-066.webp)](../assets/slides/image-segmentation/slide-066.webp)

??? note "Extracted slide text (slide 66)"

    Image Captioning
    Definition: Combines computer vision and natural language
    processing (NLP) to generate descriptive sentences for images.
    Workflow:
    • Image → Feature Extraction using CNN (e.g., ResNet, Inception)
    • Feature Vector → Sequence Generator (e.g., LSTM or
    Transformer)
    • Output → Natural language sentence
    Role of Image Segmentation:
    • Identifies objects and their spatial relationships.
    • Focus on salient regions for detailed description.
    Applications:
    • Assisting visually impaired users
    • Image indexing and retrieval
    • Social media automation


### Slide 67: Slide 67 {#slide-67}

[![Lecture 10, slide 67](../assets/slides/image-segmentation/slide-067.webp)](../assets/slides/image-segmentation/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 68: Definition: A task where an AI model answers questions about the {#slide-68}

[![Lecture 10, slide 68](../assets/slides/image-segmentation/slide-068.webp)](../assets/slides/image-segmentation/slide-068.webp)

??? note "Extracted slide text (slide 68)"

    Definition: A task where an AI model answers questions about the
    content of an image using both visual and textual inputs.
    Multimodal Learning: Combines computer vision (understand images)
    and natural language processing (understand questions).
    Workflow:
    Visual • Image processed using CNNs or Vision Transformers to extract features.
    • Question is encoded using LSTM or Transformers. Question
    A fusion module combines both modalities to generate an answer.Answering •
    Types of Questions:
    (VQA) • Factual: “How many people are in the image?”
    • Descriptive: “What is the woman wearing?”
    • Reasoning-based: “Is this man likely to be working?”
    Applications:
    • Visual assistance for the visually impaired
    • Educational tools and intelligent tutoring
    • Enhanced human-computer interaction


### Slide 69: Slide 69 {#slide-69}

[![Lecture 10, slide 69](../assets/slides/image-segmentation/slide-069.webp)](../assets/slides/image-segmentation/slide-069.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 70: Visual Question Answering Workflow {#slide-70}

[![Lecture 10, slide 70](../assets/slides/image-segmentation/slide-070.webp)](../assets/slides/image-segmentation/slide-070.webp)

??? note "Extracted slide text (slide 70)"

    Visual Question Answering Workflow


### Slide 71: Applications for Agriculture {#slide-71}

[![Lecture 10, slide 71](../assets/slides/image-segmentation/slide-071.webp)](../assets/slides/image-segmentation/slide-071.webp)

??? note "Extracted slide text (slide 71)"

    Applications for Agriculture
    Weed Control:
    • Differentiation between crops and weeds.
    Harvesting Automation:
    • Automated harvesting systems by identifying ripe crops from
    the rest.
    Plant Breeding:
    • Analyze plant characteristics, such as leaf area, for selecting
    and breeding plant varieties.
    Yield Estimation:
    • Identify individual fruits, flowers, or grains, to predict yield
    Disease and Stress Detection:
    • Detect anomalies in plant images that may indicate disease or
    stress conditions like nutrient deficiencies or water stress.


### Slide 72: Applications for Fashion {#slide-72}

[![Lecture 10, slide 72](../assets/slides/image-segmentation/slide-072.webp)](../assets/slides/image-segmentation/slide-072.webp)

??? note "Extracted slide text (slide 72)"

    Applications for Fashion
    Industry
    Virtual Try-Ons:
    • Create a realistic simulation of how clothes will look
    and fit on a person's body.
    Personalized Recommendations:
    • Suggest personalized fashion items to shoppers.
    Automated Product Tagging:
    • Tag clothing items in images by category, color,
    texture, and design
    Inventory Management:
    • Categorization of fashion items in warehouses.
    Design Assistance:
    • Isolate parts of garments to experiment with pattern
    changes or color modifications
    Quality Control:
    • Detect anomalies or defects in textiles and garments


### Slide 73: Satellite/Aerial Image {#slide-73}

[![Lecture 10, slide 73](../assets/slides/image-segmentation/slide-073.webp)](../assets/slides/image-segmentation/slide-073.webp)

??? note "Extracted slide text (slide 73)"

    Satellite/Aerial Image
    Analysis
    Land Cover Classification:
    • Differentiate between land covers like forests, water
    bodies, urban areas, and agricultural fields
    Urban Planning:
    • Identify buildings, roads, and other man-made
    structures for smart city planning and mapping.
    Environmental Monitoring:
    • Detect changes in natural habitats, deforestation, and
    desertification.
    Disaster Management:
    • Assess the extent of damage post-disaster, such as
    flooding, wildfires, or earthquakes.
    Climate Change Studies:
    • Evaluate climate change by observing glacier retreat,
    sea-level rise, and changes in vegetation.


### Slide 74: Tools and Libraries for {#slide-74}

[![Lecture 10, slide 74](../assets/slides/image-segmentation/slide-074.webp)](../assets/slides/image-segmentation/slide-074.webp)

??? note "Extracted slide text (slide 74)"

    Tools and Libraries for
    Image Segmentation
    OpenCV: TensorFlow & Keras:
    • Open-source computer vision library. • Open-source libraries.
    • Efficient for real-time applications. • User-friendly API for deep learning
    models.• Offers simple to advanced image
    processing functions. • Suitable for state-of-the-art image
    segmentation.MATLAB Image Processing Toolbox:
    PyTorch & torchvision:• High-level numerical computing
    environment. • Open-source machine learning library
    with dynamic computation graph.• Comprehensive tools for image
    analysis and algorithm development. • torchvision provides datasets and
    models for computer vision.• Often used for rapid prototyping in
    academia and industry. • Great for research and development
    of new models.


### Slide 75: Summary {#slide-75}

[![Lecture 10, slide 75](../assets/slides/image-segmentation/slide-075.webp)](../assets/slides/image-segmentation/slide-075.webp)

??? note "Extracted slide text (slide 75)"

    Summary
    • Segmentation is a technique that enables us to differentiate different objects in an
    image.
    • ICan be considered an image classification task at a pixel level.
    • Deep learning methods use CNNs and their modified variants
    • Semantic Segmentation finds applications in fields like autonomous driving, medical
    image analysis, aerial image processing, and more.


### Slide 76: Questions {#slide-76}

[![Lecture 10, slide 76](../assets/slides/image-segmentation/slide-076.webp)](../assets/slides/image-segmentation/slide-076.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

