# 05. Time Series Prediction

*Artificial Intelligence Applications — Lecture 5*

![Title slide](../assets/slides/time-series-prediction/slide-001.webp)

## Overview

Temporal ordering, trends, seasonality, stationarity and forecasting. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Forecasting** in the context of time series prediction.
- Explain or apply **Stationarity** in the context of time series prediction.
- Explain or apply **Autocorrelation** in the context of time series prediction.
- Explain or apply **Seasonality** in the context of time series prediction.

## Key concepts and cross-references

- [Forecasting](../concepts/forecasting.md)
- [Stationarity](../concepts/stationarity.md)
- [Autocorrelation](../concepts/autocorrelation.md)
- [Seasonality](../concepts/seasonality.md)

## Related lectures

- [Lecture 6: Regression](regression.md)
- [Lecture 7: Artificial Neural Networks](neural-networks.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Time Series Prediction

A lightweight, hands-on tutorial on time series prediction for students: trend and seasonality, baselines, smoothing, decomposition, autocorrelation, autoregressive models, prediction intervals and rolling-origin evaluation, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/time-series/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/time-series.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/time-series/index.html" title="Preview of Time Series Prediction interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Recurrent Neural Networks**](../animations/recurrent-neural-networks.md) — See how a recurrent state transports information through a sequence. *(Related film; primary placement: Lecture 7.)*

<a class="md-button md-button--primary" href="../../animations/apps/recurrent-neural-networks/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Recurrent Neural Networks ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/recurrent-neural-networks/index.html" title="Recurrent Neural Networks: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Time Series Prediction laboratory" src="../../interactive/timeseries/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/timeseries/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**70 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Slide 2 {#slide-2}

[![Lecture 5, slide 2](../assets/slides/time-series-prediction/slide-002.webp)](../assets/slides/time-series-prediction/slide-002.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 3: Slide 3 {#slide-3}

[![Lecture 5, slide 3](../assets/slides/time-series-prediction/slide-003.webp)](../assets/slides/time-series-prediction/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Slide 4 {#slide-4}

[![Lecture 5, slide 4](../assets/slides/time-series-prediction/slide-004.webp)](../assets/slides/time-series-prediction/slide-004.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 5: Slide 5 {#slide-5}

[![Lecture 5, slide 5](../assets/slides/time-series-prediction/slide-005.webp)](../assets/slides/time-series-prediction/slide-005.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 6: Slide 6 {#slide-6}

[![Lecture 5, slide 6](../assets/slides/time-series-prediction/slide-006.webp)](../assets/slides/time-series-prediction/slide-006.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 7: Slide 7 {#slide-7}

[![Lecture 5, slide 7](../assets/slides/time-series-prediction/slide-007.webp)](../assets/slides/time-series-prediction/slide-007.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 8: Autocorrelation {#slide-8}

[![Lecture 5, slide 8](../assets/slides/time-series-prediction/slide-008.webp)](../assets/slides/time-series-prediction/slide-008.webp)

??? note "Extracted slide text (slide 8)"

    Autocorrelation
    Autocorrelation is the
    degree of similarity
    between a given time
    series and a lagged
    version of itself over
    successive time
    intervals


### Slide 9: Slide 9 {#slide-9}

[![Lecture 5, slide 9](../assets/slides/time-series-prediction/slide-009.webp)](../assets/slides/time-series-prediction/slide-009.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 10: Slide 10 {#slide-10}

[![Lecture 5, slide 10](../assets/slides/time-series-prediction/slide-010.webp)](../assets/slides/time-series-prediction/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: Slide 11 {#slide-11}

[![Lecture 5, slide 11](../assets/slides/time-series-prediction/slide-011.webp)](../assets/slides/time-series-prediction/slide-011.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 12: Slide 12 {#slide-12}

[![Lecture 5, slide 12](../assets/slides/time-series-prediction/slide-012.webp)](../assets/slides/time-series-prediction/slide-012.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 13: Slide 13 {#slide-13}

[![Lecture 5, slide 13](../assets/slides/time-series-prediction/slide-013.webp)](../assets/slides/time-series-prediction/slide-013.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 14: Splitting for training  testing {#slide-14}

[![Lecture 5, slide 14](../assets/slides/time-series-prediction/slide-014.webp)](../assets/slides/time-series-prediction/slide-014.webp)

??? note "Extracted slide text (slide 14)"

    Splitting for training & testing


### Slide 15: Slide 15 {#slide-15}

[![Lecture 5, slide 15](../assets/slides/time-series-prediction/slide-015.webp)](../assets/slides/time-series-prediction/slide-015.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 16: Slide 16 {#slide-16}

[![Lecture 5, slide 16](../assets/slides/time-series-prediction/slide-016.webp)](../assets/slides/time-series-prediction/slide-016.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 17: Implementation in Python {#slide-17}

[![Lecture 5, slide 17](../assets/slides/time-series-prediction/slide-017.webp)](../assets/slides/time-series-prediction/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    Implementation in Python
    • Walk-Forward Validation
    • Expanding Window Validation
    • Sliding Window Validation


### Slide 18: Comparison of cross-validation methods {#slide-18}

[![Lecture 5, slide 18](../assets/slides/time-series-prediction/slide-018.webp)](../assets/slides/time-series-prediction/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    Comparison of cross-validation methods


### Slide 19: Slide 19 {#slide-19}

[![Lecture 5, slide 19](../assets/slides/time-series-prediction/slide-019.webp)](../assets/slides/time-series-prediction/slide-019.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 20: Slide 20 {#slide-20}

[![Lecture 5, slide 20](../assets/slides/time-series-prediction/slide-020.webp)](../assets/slides/time-series-prediction/slide-020.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 21: Slide 21 {#slide-21}

[![Lecture 5, slide 21](../assets/slides/time-series-prediction/slide-021.webp)](../assets/slides/time-series-prediction/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Model Based Time Series Forecasting {#slide-22}

[![Lecture 5, slide 22](../assets/slides/time-series-prediction/slide-022.webp)](../assets/slides/time-series-prediction/slide-022.webp)

??? note "Extracted slide text (slide 22)"

    Model Based Time Series Forecasting


### Slide 23: Time Series Prediction Workflow {#slide-23}

[![Lecture 5, slide 23](../assets/slides/time-series-prediction/slide-023.webp)](../assets/slides/time-series-prediction/slide-023.webp)

??? note "Extracted slide text (slide 23)"

    Time Series Prediction Workflow


### Slide 24: Slide 24 {#slide-24}

[![Lecture 5, slide 24](../assets/slides/time-series-prediction/slide-024.webp)](../assets/slides/time-series-prediction/slide-024.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: K-step ahead prediction {#slide-25}

[![Lecture 5, slide 25](../assets/slides/time-series-prediction/slide-025.webp)](../assets/slides/time-series-prediction/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Slide 26 {#slide-26}

[![Lecture 5, slide 26](../assets/slides/time-series-prediction/slide-026.webp)](../assets/slides/time-series-prediction/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Multi-variate Time Series {#slide-27}

[![Lecture 5, slide 27](../assets/slides/time-series-prediction/slide-027.webp)](../assets/slides/time-series-prediction/slide-027.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 28: Slide 28 {#slide-28}

[![Lecture 5, slide 28](../assets/slides/time-series-prediction/slide-028.webp)](../assets/slides/time-series-prediction/slide-028.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 29: Model Performance {#slide-29}

[![Lecture 5, slide 29](../assets/slides/time-series-prediction/slide-029.webp)](../assets/slides/time-series-prediction/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    Model Performance
    Visualization
    Error Histogram:
    • Shows how errors are distributed
    • Can help to detect bias and outliers


### Slide 30: Model Performance {#slide-30}

[![Lecture 5, slide 30](../assets/slides/time-series-prediction/slide-030.webp)](../assets/slides/time-series-prediction/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    Model Performance
    Visualization
    Regression Plot:
    • Assessing accuracy and fit
    • Detecting bias and outliers


### Slide 31: Slide 31 {#slide-31}

[![Lecture 5, slide 31](../assets/slides/time-series-prediction/slide-031.webp)](../assets/slides/time-series-prediction/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    Model
    Performance
    Visualization
    Prediction Interval Plot


### Slide 32: Model Performance {#slide-32}

[![Lecture 5, slide 32](../assets/slides/time-series-prediction/slide-032.webp)](../assets/slides/time-series-prediction/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Model Performance
    Visualization
    Taylor Diagram
    • Allows for multi-metric model
    comparison


### Slide 33: Slide 33 {#slide-33}

[![Lecture 5, slide 33](../assets/slides/time-series-prediction/slide-033.webp)](../assets/slides/time-series-prediction/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Model
    Performance
    Visualization
    Bland-Altman Plot
    • Visualizes agreement
    • Identify any bias
    • Detect outliers


### Slide 34:  An additive regressive {#slide-34}

[![Lecture 5, slide 34](../assets/slides/time-series-prediction/slide-034.webp)](../assets/slides/time-series-prediction/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    • An additive regressive
    model which can detect
    change points.
    • Forecasting time series
    with strong multiple
    seasonalities at day level,
    week level, year level etc.
    and trend.
    • Decomposes the time
    series into components of
    trend gt, seasonality St and
    holidays ht.
    • Intuitive parameters that
    can be set by non-experts
    34 for better forecasts.


### Slide 35: Slide 35 {#slide-35}

[![Lecture 5, slide 35](../assets/slides/time-series-prediction/slide-035.webp)](../assets/slides/time-series-prediction/slide-035.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 36: 1. Machine Learning Algorithms: {#slide-36}

[![Lecture 5, slide 36](../assets/slides/time-series-prediction/slide-036.webp)](../assets/slides/time-series-prediction/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    1. Machine Learning Algorithms:
    – Algorithms like decision trees, random forests, and gradient boosting machines
    – Support Vector Machines (SVMs) for regression
    2. Neural Networks:Machine Learning – Feedforward neural networks
    Recurrent Neural Networks (RNNs), esp. Long Short-Term Memory networks (LSTMs) Models for – – Convolutional Neural Networks (CNNs)
    3. Ensemble Methods: Forecasting – Combining forecasts from multiple models (ensemble methods) can improve accuracy
    4. Deep Learning:
    – Such as Temporal Convolutional Networks (TCNs) and Transformers
    5. Hybrid Models:
    – Combining machine learning methods with traditional time series models


### Slide 37: Artificial Neural {#slide-37}

[![Lecture 5, slide 37](../assets/slides/time-series-prediction/slide-037.webp)](../assets/slides/time-series-prediction/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Artificial Neural
    Network
    • Input Layer: Inputs are a sequence of data
    points from the past. Each neuron in the input
    layer represents a time step.
    • Hidden Layer: Actual processing is done
    through a combination of weights and
    activation functions. The hidden layer captures
    the patterns in the data.
    • Output Layer: Output is the prediction for the
    next time step (t). This is typically a single
    neuron for one-step-ahead prediction.


### Slide 38: Sliding Window (Moving Window) {#slide-38}

[![Lecture 5, slide 38](../assets/slides/time-series-prediction/slide-038.webp)](../assets/slides/time-series-prediction/slide-038.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 39: Sliding {#slide-39}

[![Lecture 5, slide 39](../assets/slides/time-series-prediction/slide-039.webp)](../assets/slides/time-series-prediction/slide-039.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 40: MLP architecture for the time- {#slide-40}

[![Lecture 5, slide 40](../assets/slides/time-series-prediction/slide-040.webp)](../assets/slides/time-series-prediction/slide-040.webp)

??? note "Extracted slide text (slide 40)"

    MLP architecture for the time-
    series forecasting model


### Slide 41: Example in {#slide-41}

[![Lecture 5, slide 41](../assets/slides/time-series-prediction/slide-041.webp)](../assets/slides/time-series-prediction/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 5, slide 42](../assets/slides/time-series-prediction/slide-042.webp)](../assets/slides/time-series-prediction/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Example in {#slide-43}

[![Lecture 5, slide 43](../assets/slides/time-series-prediction/slide-043.webp)](../assets/slides/time-series-prediction/slide-043.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 44: Slide 44 {#slide-44}

[![Lecture 5, slide 44](../assets/slides/time-series-prediction/slide-044.webp)](../assets/slides/time-series-prediction/slide-044.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 45: Seq2seq model for time series prediction {#slide-45}

[![Lecture 5, slide 45](../assets/slides/time-series-prediction/slide-045.webp)](../assets/slides/time-series-prediction/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    Seq2seq model for time series prediction


### Slide 46: Recurrent Seq2Seq Model {#slide-46}

[![Lecture 5, slide 46](../assets/slides/time-series-prediction/slide-046.webp)](../assets/slides/time-series-prediction/slide-046.webp)


> **🎞️ Related animation:** [Recurrent Neural Networks](../animations/recurrent-neural-networks.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 47: Seq2seq model architecture using LSTM networks {#slide-47}

[![Lecture 5, slide 47](../assets/slides/time-series-prediction/slide-047.webp)](../assets/slides/time-series-prediction/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    Seq2seq model architecture using LSTM networks


### Slide 48: Convolutional Neural Networks for Time Series {#slide-48}

[![Lecture 5, slide 48](../assets/slides/time-series-prediction/slide-048.webp)](../assets/slides/time-series-prediction/slide-048.webp)

??? note "Extracted slide text (slide 48)"

    Convolutional Neural Networks for Time Series
    Prediction
    • Capture Local Patterns: CNNs are effective at detecting
    short-term temporal dependencies in time series data
    using convolutional filters.
    • Input as Temporal Sequences: Time series data is
    reshaped into 1D sequences suitable for 1D
    convolutions.
    • Sliding Window Mechanism: Convolutional kernels
    slide over the input time steps to extract meaningful
    features.
    • Parameter Sharing: Reduces the number of trainable
    parameters compared to fully connected networks,
    improving efficiency.
    • Multiple Feature Maps: Filters can learn different
    patterns such as trends, spikes, or oscillations
    simultaneously.
    • Pooling Layers (optional): Help reduce dimensionality
    and focus on the most important features.


### Slide 49: Slide 49 {#slide-49}

[![Lecture 5, slide 49](../assets/slides/time-series-prediction/slide-049.webp)](../assets/slides/time-series-prediction/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: CNN for time series forecasting {#slide-50}

[![Lecture 5, slide 50](../assets/slides/time-series-prediction/slide-050.webp)](../assets/slides/time-series-prediction/slide-050.webp)

??? note "Extracted slide text (slide 50)"

    CNN for time series forecasting


### Slide 51: Slide 51 {#slide-51}

[![Lecture 5, slide 51](../assets/slides/time-series-prediction/slide-051.webp)](../assets/slides/time-series-prediction/slide-051.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 52: Example in {#slide-52}

[![Lecture 5, slide 52](../assets/slides/time-series-prediction/slide-052.webp)](../assets/slides/time-series-prediction/slide-052.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 53: Slide 53 {#slide-53}

[![Lecture 5, slide 53](../assets/slides/time-series-prediction/slide-053.webp)](../assets/slides/time-series-prediction/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: Temporal Convolutional {#slide-54}

[![Lecture 5, slide 54](../assets/slides/time-series-prediction/slide-054.webp)](../assets/slides/time-series-prediction/slide-054.webp)

??? note "Extracted slide text (slide 54)"

    Temporal Convolutional
    Networks (TCNs) for
    time series prediction
    Dilated Convolution Mechanism:
    • Used in Temporal Convolutional Networks
    (TCNs) to efficiently capture long-range
    temporal dependencies in time series data.
    Expanded Receptive Field:
    • Dilation allows the model to "see" further back
    in time without increasing the kernel size or
    depth of the network.
    Efficient Temporal Feature Extraction:
    • Enables learning from both short-term and
    long-term dependencies in the time series.


### Slide 55: Transformer {#slide-55}

[![Lecture 5, slide 55](../assets/slides/time-series-prediction/slide-055.webp)](../assets/slides/time-series-prediction/slide-055.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 56: Slide 56 {#slide-56}

[![Lecture 5, slide 56](../assets/slides/time-series-prediction/slide-056.webp)](../assets/slides/time-series-prediction/slide-056.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 57: Example of Transformer in Python {#slide-57}

[![Lecture 5, slide 57](../assets/slides/time-series-prediction/slide-057.webp)](../assets/slides/time-series-prediction/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    Example of Transformer in Python


### Slide 58: Slide 58 {#slide-58}

[![Lecture 5, slide 58](../assets/slides/time-series-prediction/slide-058.webp)](../assets/slides/time-series-prediction/slide-058.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 59:  Autoformer is a Transformer based model that {#slide-59}

[![Lecture 5, slide 59](../assets/slides/time-series-prediction/slide-059.webp)](../assets/slides/time-series-prediction/slide-059.webp)

??? note "Extracted slide text (slide 59)"

    • Autoformer is a Transformer based model that
    follows residual and encoder-decoderAutoformer architecture but reconstructs the Transformer into
    a decomposition forecasting architecture.


### Slide 60: Slide 60 {#slide-60}

[![Lecture 5, slide 60](../assets/slides/time-series-prediction/slide-060.webp)](../assets/slides/time-series-prediction/slide-060.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 61: Variational {#slide-61}

[![Lecture 5, slide 61](../assets/slides/time-series-prediction/slide-061.webp)](../assets/slides/time-series-prediction/slide-061.webp)

??? note "Extracted slide text (slide 61)"

    Variational
    Autoencoder
    for Probabilistic
    Time Series
    Forecasting


### Slide 62: Slide 62 {#slide-62}

[![Lecture 5, slide 62](../assets/slides/time-series-prediction/slide-062.webp)](../assets/slides/time-series-prediction/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Example of Probabilistic {#slide-63}

[![Lecture 5, slide 63](../assets/slides/time-series-prediction/slide-063.webp)](../assets/slides/time-series-prediction/slide-063.webp)

??? note "Extracted slide text (slide 63)"

    Example of Probabilistic
    Forecasting


### Slide 64: Slide 64 {#slide-64}

[![Lecture 5, slide 64](../assets/slides/time-series-prediction/slide-064.webp)](../assets/slides/time-series-prediction/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Slide 65 {#slide-65}

[![Lecture 5, slide 65](../assets/slides/time-series-prediction/slide-065.webp)](../assets/slides/time-series-prediction/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 66: Slide 66 {#slide-66}

[![Lecture 5, slide 66](../assets/slides/time-series-prediction/slide-066.webp)](../assets/slides/time-series-prediction/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Slide 67 {#slide-67}

[![Lecture 5, slide 67](../assets/slides/time-series-prediction/slide-067.webp)](../assets/slides/time-series-prediction/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 68: Example in Python {#slide-68}

[![Lecture 5, slide 68](../assets/slides/time-series-prediction/slide-068.webp)](../assets/slides/time-series-prediction/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 69: AI Applications with Time Series {#slide-69}

[![Lecture 5, slide 69](../assets/slides/time-series-prediction/slide-069.webp)](../assets/slides/time-series-prediction/slide-069.webp)

??? note "Extracted slide text (slide 69)"

    AI Applications with Time Series


### Slide 70: Slide 70 {#slide-70}

[![Lecture 5, slide 70](../assets/slides/time-series-prediction/slide-070.webp)](../assets/slides/time-series-prediction/slide-070.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

