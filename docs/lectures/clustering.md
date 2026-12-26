# 04. Clustering

*Artificial Intelligence Applications — Lecture 4*

![Title slide](../assets/slides/clustering/slide-001.webp)

## Overview

Unsupervised learning, cluster similarity and structure discovery. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **K-means** in the context of clustering.
- Explain or apply **Distance metrics** in the context of clustering.
- Explain or apply **Unsupervised learning** in the context of clustering.
- Explain or apply **Dimensionality** in the context of clustering.

## Key concepts and cross-references

- [K-means](../concepts/k-means.md)
- [Distance metrics](../concepts/distance-metrics.md)
- [Unsupervised learning](../concepts/unsupervised-learning.md)
- [Dimensionality](../concepts/dimensionality.md)

## Related lectures

- [Lecture 3: Feature Engineering](feature-engineering.md)
- [Lecture 2: Recommender Systems](recommender-systems.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Clustering

A lightweight, hands-on tutorial on clustering for students: distances and scaling, k-means, elbow and silhouette, hierarchical clustering, DBSCAN and Gaussian mixtures, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/clustering/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/clustering.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/clustering/index.html" title="Preview of Clustering interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Clustering**](../animations/clustering.md) — See how unlabeled points can be organized into groups based on similarity. 
- [**K-Nearest Neighbors**](../animations/knn.md) — Illustrate how nearby examples can vote on a prediction. *(Related film; primary placement: Lecture 2.)*
- [**Unsupervised Learning**](../animations/unsupervised-learning.md) — Examine how models discover patterns without labeled training targets. 

<a class="md-button md-button--primary" href="../../animations/apps/clustering/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Clustering ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/clustering/index.html" title="Clustering: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Clustering laboratory" src="../../interactive/kmeans/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/kmeans/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**68 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Slide 2 {#slide-2}

[![Lecture 4, slide 2](../assets/slides/clustering/slide-002.webp)](../assets/slides/clustering/slide-002.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 3: Slide 3 {#slide-3}

[![Lecture 4, slide 3](../assets/slides/clustering/slide-003.webp)](../assets/slides/clustering/slide-003.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 4: Clustering vs Classification {#slide-4}

[![Lecture 4, slide 4](../assets/slides/clustering/slide-004.webp)](../assets/slides/clustering/slide-004.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 5: Slide 5 {#slide-5}

[![Lecture 4, slide 5](../assets/slides/clustering/slide-005.webp)](../assets/slides/clustering/slide-005.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 6: Clustering {#slide-6}

[![Lecture 4, slide 6](../assets/slides/clustering/slide-006.webp)](../assets/slides/clustering/slide-006.webp)


> **🎞️ Related animation:** [Clustering](../animations/clustering.md) · [Unsupervised Learning](../animations/unsupervised-learning.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 6)"

    Clustering
    Problem
    • Nature: Unsupervised learning technique.
    • Task: Partitioning a set of data points into groups or clusters.
    • Objective: Identify inherent structures or patterns in the data.
    • Method: Grouping similar items together while keeping dissimilar items apart.


### Slide 7:  Rule of thumb condition to form clusters. {#slide-7}

[![Lecture 4, slide 7](../assets/slides/clustering/slide-007.webp)](../assets/slides/clustering/slide-007.webp)

??? note "Extracted slide text (slide 7)"

    • Rule of thumb condition to form clusters.
    • All the elements in the same cluster should be similar andClustering
    elements of the different cluster should not be similar.


### Slide 8: Slide 8 {#slide-8}

[![Lecture 4, slide 8](../assets/slides/clustering/slide-008.webp)](../assets/slides/clustering/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: Slide 9 {#slide-9}

[![Lecture 4, slide 9](../assets/slides/clustering/slide-009.webp)](../assets/slides/clustering/slide-009.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 10: Step 2: Measure Similarity {#slide-10}

[![Lecture 4, slide 10](../assets/slides/clustering/slide-010.webp)](../assets/slides/clustering/slide-010.webp)

??? note "Extracted slide text (slide 10)"

    Step 2: Measure Similarity
    • Concept: Degree of resemblance or closeness
    between objects based on their features.
    • Purpose: Quantify likeness or resemblance,
    facilitating comparison and analysis.
    • Importance:
    • Enables tasks like clustering,
    classification, recommendation systems,
    and search.
    • Effect: Higher similarity indicates greater
    resemblance between objects based on their
    feature characteristics.


### Slide 11: Similarity Metrics {#slide-11}

[![Lecture 4, slide 11](../assets/slides/clustering/slide-011.webp)](../assets/slides/clustering/slide-011.webp)

??? note "Extracted slide text (slide 11)"

    Similarity Metrics
    • p = 1: Manhattan distance.
    • p = 2: Euclidean distance.
    • p → +∞ : Chebyshev distance.


### Slide 12: Slide 12 {#slide-12}

[![Lecture 4, slide 12](../assets/slides/clustering/slide-012.webp)](../assets/slides/clustering/slide-012.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 13: Slide 13 {#slide-13}

[![Lecture 4, slide 13](../assets/slides/clustering/slide-013.webp)](../assets/slides/clustering/slide-013.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 14: Slide 14 {#slide-14}

[![Lecture 4, slide 14](../assets/slides/clustering/slide-014.webp)](../assets/slides/clustering/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Slide 15 {#slide-15}

[![Lecture 4, slide 15](../assets/slides/clustering/slide-015.webp)](../assets/slides/clustering/slide-015.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 16: Agglomerative {#slide-16}

[![Lecture 4, slide 16](../assets/slides/clustering/slide-016.webp)](../assets/slides/clustering/slide-016.webp)

??? note "Extracted slide text (slide 16)"

    Agglomerative
    Clustering
    algorithm


### Slide 17: Hierarchical Clustering {#slide-17}

[![Lecture 4, slide 17](../assets/slides/clustering/slide-017.webp)](../assets/slides/clustering/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    Hierarchical Clustering
    clusters
    • At the beginning each node belongs to its own cluster.
    • Similarity between clusters is determined based on the
    linkage criterion and node distances.
    • At each step, pairs of similar clusters (i.e., most close) are
    merged while moving up to the hierarchy.
    • Continues until all nodes belong to the single cluster.
    • The result is a dendrogram which can be cut based on a
    given cut-off value.
    • Disadvantages:
    • Can be computationally expensive [O(n^3 )]
    dendrogram


### Slide 18: Hierarchical {#slide-18}

[![Lecture 4, slide 18](../assets/slides/clustering/slide-018.webp)](../assets/slides/clustering/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    Hierarchical
    Clustering
    • Creates a tree of clusters.
    • Well-suited to hierarchical data, such
    as taxonomies.
    • Any number of clusters can be chosen
    by cutting the tree at the right level.


### Slide 19: Construction of Proximity/Distance Matrix {#slide-19}

[![Lecture 4, slide 19](../assets/slides/clustering/slide-019.webp)](../assets/slides/clustering/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Construction of Proximity/Distance Matrix
    • A similarity measure is calculated for each pair
    of data points.
    • The distance values are organized into a square
    matrix known as the proximity or distance
    matrix.
    • The matrix has dimensions NxN, where N is the
    number of data points in the dataset.
    • Each element (i, j) of the matrix represents the
    proximity measure between data points i and j.
    • The matrix is symmetric, i -> j is the same as j -> i


### Slide 20: Slide 20 {#slide-20}

[![Lecture 4, slide 20](../assets/slides/clustering/slide-020.webp)](../assets/slides/clustering/slide-020.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 21: Agglomerative Clustering {#slide-21}

[![Lecture 4, slide 21](../assets/slides/clustering/slide-021.webp)](../assets/slides/clustering/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Slide 22 {#slide-22}

[![Lecture 4, slide 22](../assets/slides/clustering/slide-022.webp)](../assets/slides/clustering/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: Dendrogram {#slide-23}

[![Lecture 4, slide 23](../assets/slides/clustering/slide-023.webp)](../assets/slides/clustering/slide-023.webp)

??? note "Extracted slide text (slide 23)"

    Dendrogram
    • Result of hierarchical clustering
    • X-axis (Data Points): Represents individual data
    points from the dataset.
    • Y-axis (Distance): Shows the distance at which
    clusters were merged.
    • Branching Structure: Points that are connected
    at lower distances are more similar, forming
    smaller clusters first.
    • Cutting the Tree: Clusters are determined by
    cutting the dendrogram at an appropriate height


### Slide 24: Tree Cut-Off in Clustering {#slide-24}

[![Lecture 4, slide 24](../assets/slides/clustering/slide-024.webp)](../assets/slides/clustering/slide-024.webp)

??? note "Extracted slide text (slide 24)"

    Tree Cut-Off in Clustering
    • Definition: Cutting a hierarchical clustering dendrogram
    at a specific height to form distinct clusters.
    • Why Cut the Tree?
    • To determine the optimal number of clusters.
    • To group similar objects while maintaining
    meaningful segmentation.
    • How to Cut the Tree?
    • Choose a threshold distance or height in the
    dendrogram.
    • Draw a horizontal line across the dendrogram at the
    selected height.
    • Effects of Different Cut-Off Points:
    • Higher Cut-Off → Fewer, broader clusters.
    • Lower Cut-Off → More, finer clusters.


### Slide 25: Linkage between {#slide-25}

[![Lecture 4, slide 25](../assets/slides/clustering/slide-025.webp)](../assets/slides/clustering/slide-025.webp)

??? note "Extracted slide text (slide 25)"

    Linkage between
    clusters
    • Min Distance (Single Linkage): Find the
    minimum distance between any two points
    of the cluster.
    • Max Distance (Complete Linkage): Find the
    maximum distance between any two points
    of the cluster.
    • Group Average: Find the average distance
    between every two points of the clusters.
    • Ward’s Method: Similarity of clusters is
    based on the increase in squared error
    when two clusters are merged.


### Slide 26: Slide 26 {#slide-26}

[![Lecture 4, slide 26](../assets/slides/clustering/slide-026.webp)](../assets/slides/clustering/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Resulting Dendrograms {#slide-27}

[![Lecture 4, slide 27](../assets/slides/clustering/slide-027.webp)](../assets/slides/clustering/slide-027.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 28: Clustering: Example {#slide-28}

[![Lecture 4, slide 28](../assets/slides/clustering/slide-028.webp)](../assets/slides/clustering/slide-028.webp)

??? note "Extracted slide text (slide 28)"

    Clustering: Example
    Animals
    Vertebrate
    Birds Mammals >3 legs


### Slide 29: Reading the Dendrogram {#slide-29}

[![Lecture 4, slide 29](../assets/slides/clustering/slide-029.webp)](../assets/slides/clustering/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    Reading the Dendrogram
    • A tree to illustrate arrangement of clusters
    produced by hierarchical clustering
    • Records the sequence of merges (or) splits
    • Root represents all data
    • Branches represent clusters that are
    merged together
    • Height of branches represents distance or
    dissimilarity between clusters
    • Leaves represent data points
    • A visual summary of clustering process


### Slide 30: from scipy.cluster.hierarchy import dendrogram, {#slide-30}

[![Lecture 4, slide 30](../assets/slides/clustering/slide-030.webp)](../assets/slides/clustering/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    from scipy.cluster.hierarchy import dendrogram,
    linkageCreating import matplotlib.pyplot as plt
    from sklearn.datasets import make_blobs
    Dendrogram in
    # Generate some random data
    X, labels_true = make_blobs(n_samples=20, centers=3,Python cluster_std=0.70, random_state=42)
    # Create the linkage matrix
    Z = linkage(X, 'ward')
    # Plot the dendrogram
    plt.figure(figsize=(10, 8))
    plt.title('Hierarchical Clustering Dendrogram')
    plt.xlabel('sample index')
    plt.ylabel('distance')
    dendrogram(
    Z,
    leaf_rotation=90., # rotates the x axis labels
    leaf_font_size=8., # font size for labels
    )
    plt.show()


### Slide 31: Hierarchical {#slide-31}

[![Lecture 4, slide 31](../assets/slides/clustering/slide-031.webp)](../assets/slides/clustering/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    Hierarchical
    Clustering
    Demo
    https://live.yworks.com/demos/analysis/clustering/


### Slide 32:  Divisive clustering is the opposite of agglomerative clustering {#slide-32}

[![Lecture 4, slide 32](../assets/slides/clustering/slide-032.webp)](../assets/slides/clustering/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    • Divisive clustering is the opposite of agglomerative clustering
    • It starts with one cluster, which is then divided in two as a function of theDivisive
    similarities or distances in the data.
    • These new clusters are then divided, and so on until each case is a cluster.clustering


### Slide 33: Divisive {#slide-33}

[![Lecture 4, slide 33](../assets/slides/clustering/slide-033.webp)](../assets/slides/clustering/slide-033.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 34: Partitioning Clustering {#slide-34}

[![Lecture 4, slide 34](../assets/slides/clustering/slide-034.webp)](../assets/slides/clustering/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Partitioning Clustering
    • Data is divided into non-overlapping
    clusters by minimizing distance between
    data points within each cluster and
    maximizing distance between clusters
    • Examples:
    • k-means,
    • k-medoids,
    • fuzzy c-means,
    • etc.


### Slide 35: Divisive Clustering vs Partitioning Clustering {#slide-35}

[![Lecture 4, slide 35](../assets/slides/clustering/slide-035.webp)](../assets/slides/clustering/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Divisive Clustering vs Partitioning Clustering


### Slide 36: Centroid {#slide-36}

[![Lecture 4, slide 36](../assets/slides/clustering/slide-036.webp)](../assets/slides/clustering/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Centroid
    • A centroid represents the center or mean of a
    cluster in the feature space.
    • The centroid's position is determined by calculating
    the mean of all the data points' coordinates along
    each dimension within the cluster.
    • Centroid serves as a representative point for the
    cluster.
    • It captures the central tendencies or average
    characteristics of data points within the cluster.


### Slide 37: Slide 37 {#slide-37}

[![Lecture 4, slide 37](../assets/slides/clustering/slide-037.webp)](../assets/slides/clustering/slide-037.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 38: Slide 38 {#slide-38}

[![Lecture 4, slide 38](../assets/slides/clustering/slide-038.webp)](../assets/slides/clustering/slide-038.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 39: K-means: {#slide-39}

[![Lecture 4, slide 39](../assets/slides/clustering/slide-039.webp)](../assets/slides/clustering/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    K-means:
    Visualization
    • Choose (guess) the number of clusters, k
    • Randomly select 'k' data points from the dataset
    as the initial centroids.
    • Do
    • Assign each data point to closest centroid.
    • Recalculate centroids as the mean of all
    data points assigned to each cluster
    • Repeat until convergence


### Slide 40: Slide 40 {#slide-40}

[![Lecture 4, slide 40](../assets/slides/clustering/slide-040.webp)](../assets/slides/clustering/slide-040.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 41: Slide 41 {#slide-41}

[![Lecture 4, slide 41](../assets/slides/clustering/slide-041.webp)](../assets/slides/clustering/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 4, slide 42](../assets/slides/clustering/slide-042.webp)](../assets/slides/clustering/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Slide 43 {#slide-43}

[![Lecture 4, slide 43](../assets/slides/clustering/slide-043.webp)](../assets/slides/clustering/slide-043.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 44: Python example {#slide-44}

[![Lecture 4, slide 44](../assets/slides/clustering/slide-044.webp)](../assets/slides/clustering/slide-044.webp)

??? note "Extracted slide text (slide 44)"

    Python example
    from sklearn.cluster import KMeans
    # Generate synthetic data with 100 points
    X, y = make_blobs(n_samples=100, centers=3, n_features=2,
    random_state=42)
    # Apply KMeans clustering
    kmeans = KMeans(n_clusters=3)
    kmeans.fit(X)
    y_kmeans = kmeans.predict(X)
    # Plotting the results
    plt.figure(figsize=(8, 6))
    …
    plt.show()


### Slide 45: K-means {#slide-45}

[![Lecture 4, slide 45](../assets/slides/clustering/slide-045.webp)](../assets/slides/clustering/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    K-means
    Simulator
    • https://user.ceng.metu.ed
    u.tr/~akifakkus/courses/ce
    ng574/k-means/


### Slide 46: Disadvantages of K-Means  how to deal {#slide-46}

[![Lecture 4, slide 46](../assets/slides/clustering/slide-046.webp)](../assets/slides/clustering/slide-046.webp)

??? note "Extracted slide text (slide 46)"

    Disadvantages of K-Means & how to deal
    • Depends on initial values
    • For a low k, running k-means several times with different initial values and picking the
    best result.
    • As k increases, you need advanced versions of k-means to pick better values of the initial
    centroids (called k-means seeding).
    • Clustering data of varying sizes and density
    • k-means has trouble clustering data where clusters are of varying sizes and density.
    • Clustering outliers.
    • Centroids can be dragged by outliers, or outliers might get their own cluster instead of
    being ignored.
    • Scaling with number of dimensions.
    • As the number of dimensions increases, a distance-based similarity measure converges
    to a constant value between any given examples.
    • Reduce dimensionality


### Slide 47: K-Median {#slide-47}

[![Lecture 4, slide 47](../assets/slides/clustering/slide-047.webp)](../assets/slides/clustering/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    K-Median
    (K-Medoid)
    In k-means,
    • centroids are determined by
    minimizing the sum of the squares of
    the distance between a centroid
    candidate and each of its examples.
    In k-median,
    • centroids are determined by
    minimizing the sum of the distance
    between a centroid candidate and
    each of its examples.


### Slide 48: K-Median {#slide-48}

[![Lecture 4, slide 48](../assets/slides/clustering/slide-048.webp)](../assets/slides/clustering/slide-048.webp)

??? note "Extracted slide text (slide 48)"

    K-Median
    1. Initialization:
    • start by randomly selecting 'k' data points from the dataset as initial
    cluster centers.
    2. Assignment:
    • assign each data point to the nearest median based on some
    distance metric, often the Manhattan distance
    3. Update Medians:
    • updates the medians for each cluster as the median value of all data
    points along that dimension within the cluster.
    4. Iterative Optimization:
    • Repeat steps 2 and 3 iteratively until convergence.
    5. Final Clustering:
    • Resulting clusters consist of data points that are closest to the
    respective medians.


### Slide 49: Slide 49 {#slide-49}

[![Lecture 4, slide 49](../assets/slides/clustering/slide-049.webp)](../assets/slides/clustering/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: Slide 50 {#slide-50}

[![Lecture 4, slide 50](../assets/slides/clustering/slide-050.webp)](../assets/slides/clustering/slide-050.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 51: Hard  Soft Clustering {#slide-51}

[![Lecture 4, slide 51](../assets/slides/clustering/slide-051.webp)](../assets/slides/clustering/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    Hard & Soft Clustering
    Hard Clustering:
    • each data point is assigned exclusively to one
    cluster.
    • partitioning is strict, and each data point
    belongs to a single cluster with no overlap.
    • data points clearly belong to distinct groups and
    when crisp boundaries between clusters are
    desired.
    • may not be appropriate for datasets with
    overlapping clusters or when a data point could
    belong to multiple clusters simultaneously.


### Slide 52: Hard  Soft Clustering {#slide-52}

[![Lecture 4, slide 52](../assets/slides/clustering/slide-052.webp)](../assets/slides/clustering/slide-052.webp)

??? note "Extracted slide text (slide 52)"

    Hard & Soft Clustering
    Soft Clustering:
    • each data point is assigned membership scores or
    probabilities indicating the likelihood of belonging to
    each cluster.
    • The membership scores sum up to 1 across all clusters
    for each data point.
    • boundaries between clusters are fuzzy or when data
    points have partial membership in multiple clusters.
    • Useful when a data point may belong to multiple
    clusters simultaneously or when dealing with noisy or
    ambiguous data.


### Slide 53: Slide 53 {#slide-53}

[![Lecture 4, slide 53](../assets/slides/clustering/slide-053.webp)](../assets/slides/clustering/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: Fuzzy C-Means {#slide-54}

[![Lecture 4, slide 54](../assets/slides/clustering/slide-054.webp)](../assets/slides/clustering/slide-054.webp)

??? note "Extracted slide text (slide 54)"

    Fuzzy C-Means
    • Soft clustering algorithm where data points can belong
    to multiple clusters with different degrees of
    membership.
    • Unlike K-Means, which assigns each data point to
    exactly one cluster, FCM allows for a fuzzy or
    probabilistic assignment, meaning each point has a
    membership value for every cluster.
    • Uses a fuzzy membership function where each data
    point is assigned a degree of belonging to each cluster.
    • The objective function minimizes the distance between
    each point and cluster centers, weighted by their
    membership degree.
    • A parameter m (fuzziness factor) controls the level of
    cluster overlap (m > 1). Higher m results in fuzzier
    clusters.


### Slide 55: Slide 55 {#slide-55}

[![Lecture 4, slide 55](../assets/slides/clustering/slide-055.webp)](../assets/slides/clustering/slide-055.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 56: Fuzzy C-Means {#slide-56}

[![Lecture 4, slide 56](../assets/slides/clustering/slide-056.webp)](../assets/slides/clustering/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    Fuzzy C-Means
    How It Works:
    1. Initialize cluster centers randomly.
    2. Calculate membership values for each data
    point in every cluster using a fuzzy membership
    function.
    3. Compute new cluster centers based on
    weighted averages of data points.
    4. Update membership values based on the new
    cluster centers.
    5. Repeat the process until convergence (minimal
    changes in membership values or centroids).


### Slide 57: import skfuzzy as fuzz {#slide-57}

[![Lecture 4, slide 57](../assets/slides/clustering/slide-057.webp)](../assets/slides/clustering/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    import skfuzzy as fuzz
    # Generating synthetic data
    n_samples = 100Example in n_features = 2
    n_clusters = 3
    X, _ = make_blobs(n_samples=n_samples,Python
    centers=n_clusters, n_features=n_features,
    random_state=42)
    # Transpose the data array
    X_t = X.T
    # Apply the Fuzzy C-Means algorithm
    cntr, u, u0, d, jm, p, fpc = fuzz.cluster.cmeans(
    X_t, c=n_clusters, m=2, error=0.005,
    maxiter=1000, init=None)
    # Find the cluster membership for each point
    cluster_membership = np.argmax(u, axis=0)
    # Plot the clustered data


### Slide 58: Density-Based Clastering {#slide-58}

[![Lecture 4, slide 58](../assets/slides/clustering/slide-058.webp)](../assets/slides/clustering/slide-058.webp)

??? note "Extracted slide text (slide 58)"

    Density-Based Clastering
    • Density-based clustering connects
    areas of high density into clusters.
    • This allows for arbitrary-shaped
    distributions as long as dense
    areas can be connected.
    • Have difficulty with data of varying
    densities and high dimensions.
    • Do not assign outliers to clusters.


### Slide 59: Slide 59 {#slide-59}

[![Lecture 4, slide 59](../assets/slides/clustering/slide-059.webp)](../assets/slides/clustering/slide-059.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 60: Density Clustering: Example in Python {#slide-60}

[![Lecture 4, slide 60](../assets/slides/clustering/slide-060.webp)](../assets/slides/clustering/slide-060.webp)

??? note "Extracted slide text (slide 60)"

    Density Clustering: Example in Python


### Slide 61: Slide 61 {#slide-61}

[![Lecture 4, slide 61](../assets/slides/clustering/slide-061.webp)](../assets/slides/clustering/slide-061.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 62: Pair Counting: Rand Index {#slide-62}

[![Lecture 4, slide 62](../assets/slides/clustering/slide-062.webp)](../assets/slides/clustering/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Slide 63 {#slide-63}

[![Lecture 4, slide 63](../assets/slides/clustering/slide-063.webp)](../assets/slides/clustering/slide-063.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 64: Slide 64 {#slide-64}

[![Lecture 4, slide 64](../assets/slides/clustering/slide-064.webp)](../assets/slides/clustering/slide-064.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 65: Slide 65 {#slide-65}

[![Lecture 4, slide 65](../assets/slides/clustering/slide-065.webp)](../assets/slides/clustering/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 66: Slide 66 {#slide-66}

[![Lecture 4, slide 66](../assets/slides/clustering/slide-066.webp)](../assets/slides/clustering/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Summary {#slide-67}

[![Lecture 4, slide 67](../assets/slides/clustering/slide-067.webp)](../assets/slides/clustering/slide-067.webp)

??? note "Extracted slide text (slide 67)"

    Summary
    Clustering allows to Good clustering aims for We discussed major,
    discover hidden structure high cohesion within hierarchical methods such
    in unlabeled data by clusters and strong as agglomerative and
    grouping similar points separation between divisive clustering, and
    together. clusters. density-based methods.
    Hierarchical clustering
    K-means is simple but Clustering results can be
    builds a dendrogram to
    sensitive to outliers and evaluated carefully using
    show multi-level
    hard assignments, while internal and external
    relationships between
    Fuzzy C-means better metrics such as silhouette
    clusters, while density-
    handles overlapping score, Davies–Bouldin
    based clustering finds
    clusters. index, and Rand Index.
    dense regions.


### Slide 68: Questions {#slide-68}

[![Lecture 4, slide 68](../assets/slides/clustering/slide-068.webp)](../assets/slides/clustering/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

