# 02. Recommender Systems

*Artificial Intelligence Applications — Lecture 2*

![Title slide](../assets/slides/recommender-systems/slide-001.webp)

## Overview

User–item interactions, similarity, collaborative and content-based recommendation. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **User–item matrix** in the context of recommender systems.
- Explain or apply **Similarity** in the context of recommender systems.
- Explain or apply **Collaborative filtering** in the context of recommender systems.
- Explain or apply **Cold-start problem** in the context of recommender systems.

## Key concepts and cross-references

- [User–item matrix](../concepts/user-item-matrix.md)
- [Similarity](../concepts/similarity.md)
- [Collaborative filtering](../concepts/collaborative-filtering.md)
- [Cold-start problem](../concepts/cold-start.md)

## Related lectures

- [Lecture 4: Clustering](clustering.md)
- [Lecture 3: Feature Engineering](feature-engineering.md)
- [Lecture 11: AI Explainability](explainability.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Recommender Systems

A lightweight, hands-on tutorial on recommender systems for students: ratings matrix, content-based and collaborative filtering, matrix factorisation, evaluation and feedback loops, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/recommender-systems/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/recommender-systems.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/recommender-systems/index.html" title="Preview of Recommender Systems interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**K-Nearest Neighbors**](../animations/knn.md) — Illustrate how nearby examples can vote on a prediction. 

<a class="md-button md-button--primary" href="../../animations/apps/knn/index.html" target="_blank" rel="noopener">▶ Watch featured animation: K-Nearest Neighbors ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/knn/index.html" title="K-Nearest Neighbors: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Recommender Systems laboratory" src="../../interactive/recs/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/recs/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**68 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Slide 2 {#slide-2}

[![Lecture 2, slide 2](../assets/slides/recommender-systems/slide-002.webp)](../assets/slides/recommender-systems/slide-002.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 3: Problem of {#slide-3}

[![Lecture 2, slide 3](../assets/slides/recommender-systems/slide-003.webp)](../assets/slides/recommender-systems/slide-003.webp)

??? note "Extracted slide text (slide 3)"

    Problem of
    Recommendation
    • Suggesting relevant items or content to users
    based on their preferences, interests, or past
    behaviors
    • Challenge stems from vast amount of available
    information and diverse nature of user preferences
    • Users struggle to discover items that align with
    their interests due to very large number of options
    • Aim: provide personalized recommendations
    tailored to individual preferences


### Slide 4: How Recommender Systems Work {#slide-4}

[![Lecture 2, slide 4](../assets/slides/recommender-systems/slide-004.webp)](../assets/slides/recommender-systems/slide-004.webp)

??? note "Extracted slide text (slide 4)"

    How Recommender Systems Work?
    https://www.youtube.com/watch?v=n3RKsY2H-NE


### Slide 5: Main Idea: User-Item Similarity {#slide-5}

[![Lecture 2, slide 5](../assets/slides/recommender-systems/slide-005.webp)](../assets/slides/recommender-systems/slide-005.webp)


> **🎞️ Related animation:** [K-Nearest Neighbors](../animations/knn.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 5)"

    Main Idea: User-Item Similarity
    1. Compute similarity between users or items based
    on their characteristics, or past interactions.
    2. User-user similarity measures how similar users are
    in terms of their preferences, behaviors, or
    demographic attributes.
    3. Item-item similarity measures how items similar
    are in terms of their features, content, or user
    interactions.
    4. By identifying users or items that are similar to each
    other, recommendation systems can infer that
    similar users may have similar preferences and may
    like similar items.


### Slide 6: Elements of Recommender Systems {#slide-6}

[![Lecture 2, slide 6](../assets/slides/recommender-systems/slide-006.webp)](../assets/slides/recommender-systems/slide-006.webp)

??? note "Extracted slide text (slide 6)"

    Elements of Recommender Systems
    1. Items:
    • Entities recommended by the recommender system
    • Have attributes that users are interested in
    • Items have rate or value
    2. Users:
    • Users are individuals who receive recommendations
    • Users have various preferences and characteristics
    such as demographic information
    3. Transactions:
    • Potential interactions between users and the system.
    • Interaction history is used for new item
    recommendations
    • Item rating or value is based on the set of transactions


### Slide 7: Feedback (Update) in Recommender Systems {#slide-7}

[![Lecture 2, slide 7](../assets/slides/recommender-systems/slide-007.webp)](../assets/slides/recommender-systems/slide-007.webp)

??? note "Extracted slide text (slide 7)"

    Feedback (Update) in Recommender Systems
    1. Types of Feedback:
    • Explicit Feedback: direct user input such as ratings, reviews,
    likes, or dislikes provided by users for items
    • Implicit Feedback: user actions or behaviors that indicate
    preferences, such as purchases, clicks, time spent on an item.
    2. Feedback Collection:
    • For explicit feedback, users may be prompted to rate items,
    provide reviews, or indicate preferences explicitly.
    • Implicit feedback is collected passively as users interact with
    the system
    3. Model Training and Updating:
    • Feedback is used to retrain or update the recommendation
    model periodically.


### Slide 8: Types of Recommender {#slide-8}

[![Lecture 2, slide 8](../assets/slides/recommender-systems/slide-008.webp)](../assets/slides/recommender-systems/slide-008.webp)

??? note "Extracted slide text (slide 8)"

    Types of Recommender
    Systems
    1.Content-Based Recommender Systems:
    • Use similarity between items and user's preferences or
    past interactions.
    2.Collaborative Filtering Recommender Systems:
    • Use preferences of similar users or relationships
    between items.
    • User-Based: based on preferences of similar users
    • Item-Based: based on similarity between items
    3.Hybrid Recommender Systems:
    • Combine multiple techniques for more accurate
    recommendations


### Slide 9: Content-Based Recommendation {#slide-9}

[![Lecture 2, slide 9](../assets/slides/recommender-systems/slide-009.webp)](../assets/slides/recommender-systems/slide-009.webp)

??? note "Extracted slide text (slide 9)"

    Content-Based Recommendation
    • Suggesting items to users that exhibit content
    similarity to previously preferred items, determined by
    the historical preferences of these users
    • Constructed based on target item, user information,
    and interactions between the user and items.
    • User Profile: builds a profile of user's preferences
    based on their interactions with items
    • Recommendations: based on user profile
    • Neglects the actions of other users.


### Slide 10: Slide 10 {#slide-10}

[![Lecture 2, slide 10](../assets/slides/recommender-systems/slide-010.webp)](../assets/slides/recommender-systems/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: Embeddings {#slide-11}

[![Lecture 2, slide 11](../assets/slides/recommender-systems/slide-011.webp)](../assets/slides/recommender-systems/slide-011.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 12: Embedding Space {#slide-12}

[![Lecture 2, slide 12](../assets/slides/recommender-systems/slide-012.webp)](../assets/slides/recommender-systems/slide-012.webp)

??? note "Extracted slide text (slide 12)"

    Embedding Space
    • A mapping from a discrete set of items to
    recommend to a vector space is called the
    embedding space.
    • Embedding space – a space in which items
    resembling (similar to) each other are positioned
    closer to one another.
    • Dimensionality of embedding space is chosen to
    be lower than the dimensionality of the feature
    space from which the data points are drawn
    • Many recommendation systems rely on learning
    an appropriate embedding space


### Slide 13: Embedding-space based content filtering {#slide-13}

[![Lecture 2, slide 13](../assets/slides/recommender-systems/slide-013.webp)](../assets/slides/recommender-systems/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    Embedding-space based content filtering
    • Embeddings: low-dimensional vectors
    representing users and items in a continuous
    vector space
    • Vector Representation: Both users and items are
    transformed into vectors within embedding space
    • Recommendations:
    • Calculate distances between user's embedding
    and embeddings of various items
    • Items closer to user's embedding are
    recommended


### Slide 14: Similarity in Embedding Space {#slide-14}

[![Lecture 2, slide 14](../assets/slides/recommender-systems/slide-014.webp)](../assets/slides/recommender-systems/slide-014.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 15: Work with embeddings instead of features {#slide-15}

[![Lecture 2, slide 15](../assets/slides/recommender-systems/slide-015.webp)](../assets/slides/recommender-systems/slide-015.webp)

??? note "Extracted slide text (slide 15)"

    Work with embeddings instead of features


### Slide 16: Search in Embedding Space {#slide-16}

[![Lecture 2, slide 16](../assets/slides/recommender-systems/slide-016.webp)](../assets/slides/recommender-systems/slide-016.webp)

??? note "Extracted slide text (slide 16)"

    Search in Embedding Space
    1.Embedding Space
    Representation
    2.Similarity Computation
    3.Item Search Process
    4.Recommendation
    Generation
    5.Dynamic Updating


### Slide 17: Collaborative {#slide-17}

[![Lecture 2, slide 17](../assets/slides/recommender-systems/slide-017.webp)](../assets/slides/recommender-systems/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    Collaborative
    filtering
    • Assumptions:
    • Users who agreed in the past will
    agree in the future
    • Users will like similar kinds of
    items as they liked in the past
    • Uses historical user-item interaction
    data to predict what a user may like


### Slide 18: Slide 18 {#slide-18}

[![Lecture 2, slide 18](../assets/slides/recommender-systems/slide-018.webp)](../assets/slides/recommender-systems/slide-018.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 19: Slide 19 {#slide-19}

[![Lecture 2, slide 19](../assets/slides/recommender-systems/slide-019.webp)](../assets/slides/recommender-systems/slide-019.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 20: Tasks of user–based {#slide-20}

[![Lecture 2, slide 20](../assets/slides/recommender-systems/slide-020.webp)](../assets/slides/recommender-systems/slide-020.webp)

??? note "Extracted slide text (slide 20)"

    Tasks of user–based
    collaborative filtering
    • Identifying Similar Users based on their
    ratings or interactions with items
    • Predicting Ratings for an item based on
    how similar users have rated that item
    • Recommend items that have the highest
    predicted ratings


### Slide 21: Item-based {#slide-21}

[![Lecture 2, slide 21](../assets/slides/recommender-systems/slide-021.webp)](../assets/slides/recommender-systems/slide-021.webp)

??? note "Extracted slide text (slide 21)"

    Item-based
    collaborative filtering
    • Calculating Item Similarities between
    items using the ratings they've received
    from users
    • Building an Item Similarity Matrix between
    all pairs of items
    • Recommending Items that are similar to
    those the user has liked.


### Slide 22: Slide 22 {#slide-22}

[![Lecture 2, slide 22](../assets/slides/recommender-systems/slide-022.webp)](../assets/slides/recommender-systems/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: User-item matrix {#slide-23}

[![Lecture 2, slide 23](../assets/slides/recommender-systems/slide-023.webp)](../assets/slides/recommender-systems/slide-023.webp)

??? note "Extracted slide text (slide 23)"

    User-item matrix
    • Two-dimensional matrix:
    • Rows represent individual users.
    • Columns represent individual items
    • Each cell represents interaction
    between user and item.
    • Content of Matrix Cells:
    • Explicit Feedback: item rankings
    • Implicit Feedback: interactions


### Slide 24: Matrix Factorization {#slide-24}

[![Lecture 2, slide 24](../assets/slides/recommender-systems/slide-024.webp)](../assets/slides/recommender-systems/slide-024.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: Predictions for user-item interactions {#slide-25}

[![Lecture 2, slide 25](../assets/slides/recommender-systems/slide-025.webp)](../assets/slides/recommender-systems/slide-025.webp)

??? note "Extracted slide text (slide 25)"

    Predictions for user-item interactions


### Slide 26: Slide 26 {#slide-26}

[![Lecture 2, slide 26](../assets/slides/recommender-systems/slide-026.webp)](../assets/slides/recommender-systems/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Matrix {#slide-27}

[![Lecture 2, slide 27](../assets/slides/recommender-systems/slide-027.webp)](../assets/slides/recommender-systems/slide-027.webp)

??? note "Extracted slide text (slide 27)"

    Matrix
    Factorization
    using Neural
    Networks


### Slide 28: Demographic-based recommendation {#slide-28}

[![Lecture 2, slide 28](../assets/slides/recommender-systems/slide-028.webp)](../assets/slides/recommender-systems/slide-028.webp)

??? note "Extracted slide text (slide 28)"

    Demographic-based recommendation
    algorithms
    • Use demographic information about users to
    generate personalized recommendations.
    • Rely on characteristics such as age, gender,
    location, occupation, and other relevant
    demographic attributes.
    • Steps:
    1.User Profiling
    2.Segmentation (classification)
    3.Recommendation Generation
    4.Personalization


### Slide 29: K-Means Clustering: {#slide-29}

[![Lecture 2, slide 29](../assets/slides/recommender-systems/slide-029.webp)](../assets/slides/recommender-systems/slide-029.webp)

??? note "Extracted slide text (slide 29)"

    K-Means Clustering:
    Example
    • K-Means Clustering Utilization:
    • Use user characteristics such as age, gender, and viewing history.
    • Cluster features to represent group characteristics.
    • Age-Based Clustering Example:
    • Form clusters based on age groups: children, teens, youth, adults.
    • Recommend according to viewing habits of the user's age group.
    • The closer a user's age to the cluster's centroid, the more targeted
    the recommendations.
    • Classification Steps:
    • Measure similarity between user preferences and item features.
    • Select similar users as neighbors.
    • Compute predictions based on neighbor data.
    • Make recommendations to the user.


### Slide 30: Knowledge-Based {#slide-30}

[![Lecture 2, slide 30](../assets/slides/recommender-systems/slide-030.webp)](../assets/slides/recommender-systems/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    Knowledge-Based
    Recommender Systems
    1. Recommend items to users based on
    explicit knowledge about the items and
    user preferences.
    2. Recommendations are generated by
    matching user preferences with item
    attributes or features using logical
    rules or inference techniques.
    3. Example: Recommending travel
    destinations to a user based on their
    stated preferences for climate,
    activities, and budget constraints.


### Slide 31: Association Rule {#slide-31}

[![Lecture 2, slide 31](../assets/slides/recommender-systems/slide-031.webp)](../assets/slides/recommender-systems/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    Association Rule
    Based
    Recommendations


### Slide 32: Association Rules {#slide-32}

[![Lecture 2, slide 32](../assets/slides/recommender-systems/slide-032.webp)](../assets/slides/recommender-systems/slide-032.webp)

??? note "Extracted slide text (slide 32)"

    Association Rules
    • Association rules: likelihood of items being
    purchased or actions being taken in tandem.
    • "If X, then Y," suggesting that if item X is purchased, item Y is
    also likely to be purchased.
    • Support: frequency with which a rule is observed
    • proportion of transactions that include both X and Y.


### Slide 33: Using Cross-Domain and Social Data {#slide-33}

[![Lecture 2, slide 33](../assets/slides/recommender-systems/slide-033.webp)](../assets/slides/recommender-systems/slide-033.webp)

??? note "Extracted slide text (slide 33)"

    Using Cross-Domain and Social Data


### Slide 34: Cross-domain recommender {#slide-34}

[![Lecture 2, slide 34](../assets/slides/recommender-systems/slide-034.webp)](../assets/slides/recommender-systems/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Cross-domain recommender
    Traditional recommenders
    • Limited to one domain only
    Cross-domain systems
    • Use multi-domain knowledge from various
    domains, enhancing content diversity in
    recommendations.
    • Transfer knowledge across different domains
    • Improve data richness in the main domain by using
    supplement information from auxiliary domains.
    • Capture more comprehensive view of user
    preferences across multiple domains.


### Slide 35: Social {#slide-35}

[![Lecture 2, slide 35](../assets/slides/recommender-systems/slide-035.webp)](../assets/slides/recommender-systems/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Social
    Recommendation
    1. User-Item Interaction Matrix: The system starts with a
    user-item interaction matrix, which captures the
    interactions (such as ratings, views, or purchases)
    between users and items.
    2. Calculating User Rating Similarity: The system analyzes
    the user-item interaction matrix to calculate the
    similarity in ratings between different users.
    3. Predicting Scores: Based on rating similarities, the
    system predicts scores for items that a user hasn't
    interacted with yet. These predicted scores represent
    how likely a user is to prefer or rate an item.
    4. Social Network: In parallel, the system considers the
    user's social network, which includes connections or
    friendships with other users (U1, U2, U3, etc.).


### Slide 36: Social {#slide-36}

[![Lecture 2, slide 36](../assets/slides/recommender-systems/slide-036.webp)](../assets/slides/recommender-systems/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Social
    Recommendation
    5. Use Graph Embedding: The system employs graph
    embedding techniques to learn low-dimensional
    representations of the users in the social network.
    6.Predict Scores with Social Data: Using both the
    trust calculations and graph embeddings, the
    system makes additional predictions of scores.
    7.Aggregate Predictions from the user-item
    interaction data and the social data to produce a
    final set of item scores for each user.
    8.Output: a rating prediction for each item, which
    can then be used to rank items and generate a list
    of recommendations personalized to the user's
    tastes and their social context.


### Slide 37: Deep Learning in Recommendation Systems {#slide-37}

[![Lecture 2, slide 37](../assets/slides/recommender-systems/slide-037.webp)](../assets/slides/recommender-systems/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Deep Learning in Recommendation Systems
    • Embedding layers for feature learning
    • Neural network architectures
    ○Autoencoders
    ○Deep Reinforcement learning
    ○Hybrid Models


### Slide 38: Neural Network {#slide-38}

[![Lecture 2, slide 38](../assets/slides/recommender-systems/slide-038.webp)](../assets/slides/recommender-systems/slide-038.webp)

??? note "Extracted slide text (slide 38)"

    Neural Network
    Training To Learn
    Recommendations


### Slide 39: Neutral {#slide-39}

[![Lecture 2, slide 39](../assets/slides/recommender-systems/slide-039.webp)](../assets/slides/recommender-systems/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    Neutral
    Collaborative
    Filtering


### Slide 40: Autoencoders {#slide-40}

[![Lecture 2, slide 40](../assets/slides/recommender-systems/slide-040.webp)](../assets/slides/recommender-systems/slide-040.webp)

??? note "Extracted slide text (slide 40)"

    Autoencoders
    • Learns to predict what a user
    would rate an item based on
    the learned features.
    • Perform collaborative
    filtering by finding
    similarities in the learned
    compact latent space.


### Slide 41: Autoencoders {#slide-41}

[![Lecture 2, slide 41](../assets/slides/recommender-systems/slide-041.webp)](../assets/slides/recommender-systems/slide-041.webp)

??? note "Extracted slide text (slide 41)"

    Autoencoders
    Basic Structure:
    • Encoder: compresses input into a smaller,
    encoded representation. The input can be
    user ratings or item characteristics.
    • Bottleneck: encoded representation of the
    input data. It's a lower-dimensional
    embedding space that represents most
    important features.
    • Decoder: reconstructs the input data from
    the encoded representation, aiming to
    minimize difference between original input
    and reconstructed input.


### Slide 42: Hybrid Recommendation Systems {#slide-42}

[![Lecture 2, slide 42](../assets/slides/recommender-systems/slide-042.webp)](../assets/slides/recommender-systems/slide-042.webp)

??? note "Extracted slide text (slide 42)"

    Hybrid Recommendation Systems
    • Combines Multiple Approaches – Integrates
    content-based filtering and collaborative filtering
    (user-based and item-based) methods.
    • Improves Accuracy & Diversity – strengths of
    different methods to generate more precise
    recommendations.
    • Balances Personalization and Popularity –
    collaborative filtering to capture user
    preferences and content-based filtering to
    ensure personalized suggestions


### Slide 43: Slide 43 {#slide-43}

[![Lecture 2, slide 43](../assets/slides/recommender-systems/slide-043.webp)](../assets/slides/recommender-systems/slide-043.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 44: Slide 44 {#slide-44}

[![Lecture 2, slide 44](../assets/slides/recommender-systems/slide-044.webp)](../assets/slides/recommender-systems/slide-044.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 45: Recommendation System Evaluation Workflow {#slide-45}

[![Lecture 2, slide 45](../assets/slides/recommender-systems/slide-045.webp)](../assets/slides/recommender-systems/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    Recommendation System Evaluation Workflow
    1.Data Splitting
    1. Training Set
    2. Validation Set
    3. Test Set
    2.Model Training
    3.Recommendation Generation
    1. Ranking: system creates a ranked list of items
    for each user
    2. Prediction: recommender makes a prediction,
    which is a rating or engagement score.
    4.Evaluation Metrics:


### Slide 46: Evaluating Recommendation Systems {#slide-46}

[![Lecture 2, slide 46](../assets/slides/recommender-systems/slide-046.webp)](../assets/slides/recommender-systems/slide-046.webp)

??? note "Extracted slide text (slide 46)"

    Evaluating Recommendation Systems
    • Metrics: Precision, Recall, F1 score
    • Offline vs. online evaluation
    • A/B testing


### Slide 47: Slide 47 {#slide-47}

[![Lecture 2, slide 47](../assets/slides/recommender-systems/slide-047.webp)](../assets/slides/recommender-systems/slide-047.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 48: Slide 48 {#slide-48}

[![Lecture 2, slide 48](../assets/slides/recommender-systems/slide-048.webp)](../assets/slides/recommender-systems/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Slide 49 {#slide-49}

[![Lecture 2, slide 49](../assets/slides/recommender-systems/slide-049.webp)](../assets/slides/recommender-systems/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: Slide 50 {#slide-50}

[![Lecture 2, slide 50](../assets/slides/recommender-systems/slide-050.webp)](../assets/slides/recommender-systems/slide-050.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 51: Other evaluation measures {#slide-51}

[![Lecture 2, slide 51](../assets/slides/recommender-systems/slide-051.webp)](../assets/slides/recommender-systems/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    Other evaluation measures
    1.F1-Score@N: the harmonic mean of
    precision and recall. It combines both
    metrics into a single measure to balance
    their contributions.
    2.Hit Rate@N: measures how often the
    recommended top-N items contain at least
    one relevant item. It's a measure of whether
    the recommendation list is ever useful.
    3.Mean Reciprocal Rank (MRR): evaluates the
    ranking quality of the recommendation
    system by taking the reciprocal of the rank at
    which the first relevant item is found.


### Slide 52: Average PrecisionN (APN) metric {#slide-52}

[![Lecture 2, slide 52](../assets/slides/recommender-systems/slide-052.webp)](../assets/slides/recommender-systems/slide-052.webp)

??? note "Extracted slide text (slide 52)"

    Average Precision@N (AP@N) metric


### Slide 53: Average PrecisionN (APN) {#slide-53}

[![Lecture 2, slide 53](../assets/slides/recommender-systems/slide-053.webp)](../assets/slides/recommender-systems/slide-053.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 54: Combine {#slide-54}

[![Lecture 2, slide 54](../assets/slides/recommender-systems/slide-054.webp)](../assets/slides/recommender-systems/slide-054.webp)

??? note "Extracted slide text (slide 54)"

    Combine
    predictions
    from multiple
    users


### Slide 55: Slide 55 {#slide-55}

[![Lecture 2, slide 55](../assets/slides/recommender-systems/slide-055.webp)](../assets/slides/recommender-systems/slide-055.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 56: Problems in Recommendation Systems {#slide-56}

[![Lecture 2, slide 56](../assets/slides/recommender-systems/slide-056.webp)](../assets/slides/recommender-systems/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    Problems in Recommendation Systems


### Slide 57: Cold Start {#slide-57}

[![Lecture 2, slide 57](../assets/slides/recommender-systems/slide-057.webp)](../assets/slides/recommender-systems/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    Cold Start
    problem
    • Definition: challenge of
    recommending new items,
    businesses, or users due to a lack of
    interaction data.
    • High-Rated Shops (Positive
    Feedback Loop)
    • Shops with high ratings are
    shown to more users.
    • Increased visibility leads to
    more reviews and engagement.
    • Creates a self-reinforcing cycle.


### Slide 58: Cold Start {#slide-58}

[![Lecture 2, slide 58](../assets/slides/recommender-systems/slide-058.webp)](../assets/slides/recommender-systems/slide-058.webp)

??? note "Extracted slide text (slide 58)"

    Cold Start
    problem
    • Low-Rated Shops (Negative Feedback
    Loop)
    • Shops with low ratings are shown to
    fewer users.
    • Fewer interactions result in fewer
    reviews, reducing visibility.
    • Eventually disappears from
    recommendations.


### Slide 59: Cold Start {#slide-59}

[![Lecture 2, slide 59](../assets/slides/recommender-systems/slide-059.webp)](../assets/slides/recommender-systems/slide-059.webp)

??? note "Extracted slide text (slide 59)"

    Cold Start
    problem
    • Shops with No Ratings (Cold Start Issue)
    • New shops lack historical engagement
    to assess relevance.
    • Should be promoted to gather initial
    reviews.
    • If not boosted, they may never gain
    visibility and remain undiscovered.


### Slide 60: Applications {#slide-60}

[![Lecture 2, slide 60](../assets/slides/recommender-systems/slide-060.webp)](../assets/slides/recommender-systems/slide-060.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 61: Recommendation Systems in E-commerce {#slide-61}

[![Lecture 2, slide 61](../assets/slides/recommender-systems/slide-061.webp)](../assets/slides/recommender-systems/slide-061.webp)

??? note "Extracted slide text (slide 61)"

    Recommendation Systems in E-commerce
    • Examples of Implementations:
    ○Amazon: uses collaborative filtering and other algorithms to recommend
    products.
    ○Netflix: suggests movies and TV shows based on viewing history and
    ratings, keeping users engaged and reducing churn.
    ○Spotify: recommends playlists and songs to keep users listening longer,
    directly impacting their subscription-based revenue.
    • Facebook:
    ○suggests friends to users by identifying people they may know through mutual
    connections, shared communities, or real-life interactions captured on platform.
    • TikTok
    ○"For You" page is created using recommendation engine that curates content
    based on user interactions, video information, and device/account settings.
    ○Recommends users to connect with by analyzing interaction patterns, shared
    interests, and community engagement.


### Slide 62: Generic Architecture of Real-World {#slide-62}

[![Lecture 2, slide 62](../assets/slides/recommender-systems/slide-062.webp)](../assets/slides/recommender-systems/slide-062.webp)

??? note "Extracted slide text (slide 62)"

    Generic Architecture of Real-World
    Recommendation Systems


### Slide 63: Case Study: {#slide-63}

[![Lecture 2, slide 63](../assets/slides/recommender-systems/slide-063.webp)](../assets/slides/recommender-systems/slide-063.webp)

??? note "Extracted slide text (slide 63)"

    Case Study:
    Netflix Movie
    Recommendation
    System


### Slide 64: Case Study: Netflix Movie Recommendation {#slide-64}

[![Lecture 2, slide 64](../assets/slides/recommender-systems/slide-064.webp)](../assets/slides/recommender-systems/slide-064.webp)

??? note "Extracted slide text (slide 64)"

    Case Study: Netflix Movie Recommendation
    System
    • Two-tiered row-based ranking system
    • Within each row (strongest
    recommendations on the left)
    • Across rows (strongest
    recommendations on top)
    How does Netflix recommend movies? The Netflix Recommender System:
    https://www.youtube.com/watch?v=ZspR5PZemcs Algorithms, Business Value, and Innovation,
    https://doi.org/10.1145/2843948


### Slide 65: Slide 65 {#slide-65}

[![Lecture 2, slide 65](../assets/slides/recommender-systems/slide-065.webp)](../assets/slides/recommender-systems/slide-065.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 66: Case Study: {#slide-66}

[![Lecture 2, slide 66](../assets/slides/recommender-systems/slide-066.webp)](../assets/slides/recommender-systems/slide-066.webp)

??? note "Extracted slide text (slide 66)"

    Case Study:
    Netflix Movie
    Recommendation
    System


### Slide 67: Case Study: Generative AI based Recommendation {#slide-67}

[![Lecture 2, slide 67](../assets/slides/recommender-systems/slide-067.webp)](../assets/slides/recommender-systems/slide-067.webp)

??? note "Extracted slide text (slide 67)"

    Case Study: Generative AI based Recommendation
    Engine on Azure Cloud


### Slide 68: Questions {#slide-68}

[![Lecture 2, slide 68](../assets/slides/recommender-systems/slide-068.webp)](../assets/slides/recommender-systems/slide-068.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

