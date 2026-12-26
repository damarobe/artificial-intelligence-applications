# 08. Reinforcement Learning

*Artificial Intelligence Applications — Lecture 8*

![Title slide](../assets/slides/reinforcement-learning/slide-001.webp)

## Overview

Agent–environment interaction, policies, reward, action and state. This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.

## Learning objectives

After studying this lecture, students should be able to:

- Explain or apply **Agent** in the context of reinforcement learning.
- Explain or apply **Policy** in the context of reinforcement learning.
- Explain or apply **Reward** in the context of reinforcement learning.
- Explain or apply **Q-learning** in the context of reinforcement learning.

## Key concepts and cross-references

- [Agent](../concepts/agent.md)
- [Policy](../concepts/policy.md)
- [Reward](../concepts/reward.md)
- [Q-learning](../concepts/q-learning.md)

## Related lectures

- [Lecture 1: Decision Trees](decision-trees.md)
- [Lecture 7: Artificial Neural Networks](neural-networks.md)

<!-- BEGIN INTERACTIVE TUTORIALS -->
## Full interactive tutorials

These hands-on tutorials complement the lecture slides with **step-by-step explanations, live computational demonstrations, and interactive visualizations**. Explore them in a separate tab for the best learning experience.

### Reinforcement Learning

A lightweight, hands-on tutorial on reinforcement learning for students: bandits, discounting, value iteration, Q-learning and reward design, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../../tutorials/apps/reinforcement-learning/index.html" target="_blank" rel="noopener">Open interactive tutorial ↗</a> &nbsp; [Objectives and sections](../tutorials/reinforcement-learning.md)

<small>Approximately 30 minutes · 7 interactive figures+ self-check quiz</small>

??? example "Preview this tutorial here"
    <iframe class="tutorial-frame" src="../../tutorials/apps/reinforcement-learning/index.html" title="Preview of Reinforcement Learning interactive tutorial" loading="lazy"></iframe>

    For a larger view, choose **Open interactive tutorial** above.

<!-- END INTERACTIVE TUTORIALS -->

<!-- BEGIN ANIMATED EXPLANATIONS -->
## Short animated explanations

These cinematic WebGL films complement the **lecture slides** and the **interactive tutorials**. They are explanatory animations with sound (play/replay), not editable algorithm simulators. **Open a film in its own tab** for the most reliable viewing experience.

- [**Reinforcement Learning**](../animations/reinforcement-learning.md) — Watch the agent–environment feedback loop and learning from rewards. 

<a class="md-button md-button--primary" href="../../animations/apps/reinforcement-learning/index.html" target="_blank" rel="noopener">▶ Watch featured animation: Reinforcement Learning ↗</a>

??? example "Play the featured film inside this lecture"
    <iframe class="animation-frame" src="../../animations/apps/reinforcement-learning/index.html" title="Reinforcement Learning: WebGL animation" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>

    Click **Play film** inside the player to enable sound. If it does not display, use the button above in a WebGL2-capable browser.

[Browse the complete animation collection](../animations/index.md)

<!-- END ANIMATED EXPLANATIONS -->

## Interactive laboratory

<iframe class="lab-frame" title="Interactive Reinforcement Learning laboratory" src="../../interactive/rl/index.html" loading="lazy"></iframe>

[Open the interactive laboratory separately](../interactive/rl/index.html)

!!! tip "Teaching note"
    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.

## Original lecture — slide-by-slide reference

**76 slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.


### Slide 2: Slide 2 {#slide-2}

[![Lecture 8, slide 2](../assets/slides/reinforcement-learning/slide-002.webp)](../assets/slides/reinforcement-learning/slide-002.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 3: Components of Reinforcement Learning {#slide-3}

[![Lecture 8, slide 3](../assets/slides/reinforcement-learning/slide-003.webp)](../assets/slides/reinforcement-learning/slide-003.webp)


> **🎞️ Related animation:** [Reinforcement Learning](../animations/reinforcement-learning.md). Watch the film after examining this slide, then return to the lecture for the formal explanation.

??? note "Extracted slide text (slide 3)"

    Components of Reinforcement Learning
    Agent:
    • Acts in environment to solve a problem
    • On each step, the agent receives a reward
    • Agent aims is to maximize the total reward
    over time
    Environment:
    • External system the agent interacts with
    • Provides states to the agent, receives
    actions from agent, transitions to new
    states and provides rewards.


### Slide 4: Components of Reinforcement Learning {#slide-4}

[![Lecture 8, slide 4](../assets/slides/reinforcement-learning/slide-004.webp)](../assets/slides/reinforcement-learning/slide-004.webp)

??? note "Extracted slide text (slide 4)"

    Components of Reinforcement Learning
    Action:
    • Choice made by agent that affects its
    interaction with environment
    State:
    • Representation of current situation in
    environment
    Reward:
    • Feedback to agent indicating how its
    actions are good
    Policy:
    • Mapping from states to actions that defines
    how agent behaves


### Slide 5: Principles of Reinforcement Learning {#slide-5}

[![Lecture 8, slide 5](../assets/slides/reinforcement-learning/slide-005.webp)](../assets/slides/reinforcement-learning/slide-005.webp)

??? note "Extracted slide text (slide 5)"

    Principles of Reinforcement Learning
    Learning through Interaction:
    • Agent gains knowledge by performing actions
    within environment and observing outcomes
    of these actions.
    • Agent is not told which actions to take but
    must discover them through trial and error.
    Goal Defined by Reward:
    • Reward is a feedback mechanism that
    indicates how well agent is doing at any given
    moment and guides its future actions.
    • The agent's objective is to maximize reward
    over time.


### Slide 6: Principles of Reinforcement Learning {#slide-6}

[![Lecture 8, slide 6](../assets/slides/reinforcement-learning/slide-006.webp)](../assets/slides/reinforcement-learning/slide-006.webp)

??? note "Extracted slide text (slide 6)"

    Principles of Reinforcement Learning
    Perception and Influence:
    • Agent must have ability to sense the state of
    the environment, which informs the agent's
    decision-making process.
    • Agent takes actions that can influence the
    future state of the environment, seeking to
    steer it toward states that are more rewarding.
    State Representation:
    • State is described using a feature-vector, which
    includes attributes or characteristics of the
    current situation.
    • State helps the agent to identify and
    differentiate between different scenarios it
    encounters.


### Slide 7: Reward {#slide-7}

[![Lecture 8, slide 7](../assets/slides/reinforcement-learning/slide-007.webp)](../assets/slides/reinforcement-learning/slide-007.webp)

??? note "Extracted slide text (slide 7)"

    Reward
    The reward defines the goal
    On each time step, the
    environment sends the reward
    to the agent
    The agent’s objective is to
    maximise the total reward that
    it receives over the long run
    The reward signal is used to
    alter the policy


### Slide 8: Slide 8 {#slide-8}

[![Lecture 8, slide 8](../assets/slides/reinforcement-learning/slide-008.webp)](../assets/slides/reinforcement-learning/slide-008.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 9: Value Function {#slide-9}

[![Lecture 8, slide 9](../assets/slides/reinforcement-learning/slide-009.webp)](../assets/slides/reinforcement-learning/slide-009.webp)

??? note "Extracted slide text (slide 9)"

    Value Function
    Reward signal indicates what is good in the short run
    Value function indicates what is good in the long run
    Value of a state is the total reward an agent can accumulate over future, starting in
    that state
    Compute the value using the states that are likely to follow the current state and the
    rewards available in those states
    Use the values to make and evaluate decisions
    Action choices are made based on value judgements


### Slide 10: Slide 10 {#slide-10}

[![Lecture 8, slide 10](../assets/slides/reinforcement-learning/slide-010.webp)](../assets/slides/reinforcement-learning/slide-010.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 11: Slide 11 {#slide-11}

[![Lecture 8, slide 11](../assets/slides/reinforcement-learning/slide-011.webp)](../assets/slides/reinforcement-learning/slide-011.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 12: Slide 12 {#slide-12}

[![Lecture 8, slide 12](../assets/slides/reinforcement-learning/slide-012.webp)](../assets/slides/reinforcement-learning/slide-012.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 13: Types of Policy {#slide-13}

[![Lecture 8, slide 13](../assets/slides/reinforcement-learning/slide-013.webp)](../assets/slides/reinforcement-learning/slide-013.webp)

??? note "Extracted slide text (slide 13)"

    Types of Policy
    Deterministic Policy: For any given state,
    will always produce the same action.
    Stochastic (Random) Policy: assigns
    probabilities to each action in each state,
    allowing for random selection of action.


### Slide 14: Deterministic Policy {#slide-14}

[![Lecture 8, slide 14](../assets/slides/reinforcement-learning/slide-014.webp)](../assets/slides/reinforcement-learning/slide-014.webp)

??? note "Extracted slide text (slide 14)"

    Deterministic Policy
    Definition:
    A deterministic policy directly maps each
    state to a specific action.
    Action Selection:
    Agent consistently picks the same action
    whenever it encounters the same state.
    Why Use Deterministic Policies?
    Simpler to implement and understand.
    Efficient in stable and predictable
    environments.


### Slide 15: Stochastic Policy {#slide-15}

[![Lecture 8, slide 15](../assets/slides/reinforcement-learning/slide-015.webp)](../assets/slides/reinforcement-learning/slide-015.webp)

??? note "Extracted slide text (slide 15)"

    Stochastic Policy
    Definition:
    A stochastic policy maps each state to a
    probability distribution over possible actions.
    Action Selection:
    For eachstate, agent randomly selects action
    according to probabilities defined by policy.
    Why Use Stochastic Policies?
    Useful when uncertainty or variability is
    important.
    Good for problems with multiple good
    actions.


### Slide 16: ϵ-Greedy Strategy {#slide-16}

[![Lecture 8, slide 16](../assets/slides/reinforcement-learning/slide-016.webp)](../assets/slides/reinforcement-learning/slide-016.webp)

??? note "Extracted slide text (slide 16)"

    ϵ-Greedy Strategy
    • ϵ-Greedy Strategy:
    • Agent takes best action according to
    current policy (exploitation) but with
    probability ϵ, it chooses an action at
    random (exploration).
    • Decay Schedules for ϵ-Greedy:
    • Value of ϵ can be decayed gradually.
    • Early in learning, a higher ϵ
    encourages more exploration.
    • As learning progresses, ϵ decreases to
    use learned policy more frequently.


### Slide 17: Model-Based and Model-Free Learning {#slide-17}

[![Lecture 8, slide 17](../assets/slides/reinforcement-learning/slide-017.webp)](../assets/slides/reinforcement-learning/slide-017.webp)

??? note "Extracted slide text (slide 17)"

    Model-Based and Model-Free Learning
    • Model-Based RL:
    • Build a model to predict next state and reward,
    and make decisions to maximize expected rewards
    • Model-Free RL:
    • Learns a policy or value function from experiences
    collected by interacting with environment.
    • Value-based methods
    • Find the value function - how good it is to be in
    each state, or to perform a particular action in
    each state
    • Policy-based methods
    • Learn policy parameters as a set of weights by
    gradient descent on some performance measure


### Slide 18: Model-Based Reinforcement Learning {#slide-18}

[![Lecture 8, slide 18](../assets/slides/reinforcement-learning/slide-018.webp)](../assets/slides/reinforcement-learning/slide-018.webp)

??? note "Extracted slide text (slide 18)"

    Model-Based Reinforcement Learning


### Slide 19: Model-Free Reinforcement Learning {#slide-19}

[![Lecture 8, slide 19](../assets/slides/reinforcement-learning/slide-019.webp)](../assets/slides/reinforcement-learning/slide-019.webp)

??? note "Extracted slide text (slide 19)"

    Model-Free Reinforcement Learning


### Slide 20: Learning Algorithms in RL {#slide-20}

[![Lecture 8, slide 20](../assets/slides/reinforcement-learning/slide-020.webp)](../assets/slides/reinforcement-learning/slide-020.webp)

??? note "Extracted slide text (slide 20)"

    Learning Algorithms in RL
    Model-Free Algorithms:
    • Value-Based:
    • Q-Learning: Learns the optimal action-value function without requiring a model of the
    environment.
    • DQN (Deep Q-Network): Extends Q-learning by using DNNs to approximate action-value function
    and experience replay to stabilize learning.
    • Policy-Based:
    • PPO (Proximal Policy Optimization): Uses a surrogate objective function to take larger update steps
    by clipping policy ratio
    Model-Based Algorithms:
    • Monte Carlo Tree Search (MCTS): building a search tree to evaluate moves by simulating games.
    Hybrid Algorithms:
    • AlphaZero/AlphaGo: Combines DNNs with Monte Carlo Tree Search, learning to predict both move
    probabilities and expected outcome without prior domain knowledge.


### Slide 21: Slide 21 {#slide-21}

[![Lecture 8, slide 21](../assets/slides/reinforcement-learning/slide-021.webp)](../assets/slides/reinforcement-learning/slide-021.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 22: Q-Table {#slide-22}

[![Lecture 8, slide 22](../assets/slides/reinforcement-learning/slide-022.webp)](../assets/slides/reinforcement-learning/slide-022.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 23: Q-value Update {#slide-23}

[![Lecture 8, slide 23](../assets/slides/reinforcement-learning/slide-023.webp)](../assets/slides/reinforcement-learning/slide-023.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 24: Slide 24 {#slide-24}

[![Lecture 8, slide 24](../assets/slides/reinforcement-learning/slide-024.webp)](../assets/slides/reinforcement-learning/slide-024.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 25: Slide 25 {#slide-25}

[![Lecture 8, slide 25](../assets/slides/reinforcement-learning/slide-025.webp)](../assets/slides/reinforcement-learning/slide-025.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 26: Deep Q-Networks (DNN) {#slide-26}

[![Lecture 8, slide 26](../assets/slides/reinforcement-learning/slide-026.webp)](../assets/slides/reinforcement-learning/slide-026.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 27: Q-Networks {#slide-27}

[![Lecture 8, slide 27](../assets/slides/reinforcement-learning/slide-027.webp)](../assets/slides/reinforcement-learning/slide-027.webp)

??? note "Extracted slide text (slide 27)"

    Q-Networks
    Neural network learns
    accurate Q-value
    estimates for each state
    Neural network has a
    separate output unit for
    each possible action


### Slide 28: Slide 28 {#slide-28}

[![Lecture 8, slide 28](../assets/slides/reinforcement-learning/slide-028.webp)](../assets/slides/reinforcement-learning/slide-028.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 29: Slide 29 {#slide-29}

[![Lecture 8, slide 29](../assets/slides/reinforcement-learning/slide-029.webp)](../assets/slides/reinforcement-learning/slide-029.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 30: DQN training {#slide-30}

[![Lecture 8, slide 30](../assets/slides/reinforcement-learning/slide-030.webp)](../assets/slides/reinforcement-learning/slide-030.webp)

??? note "Extracted slide text (slide 30)"

    DQN training
    problems
    • Highly correlated sequential experiences
    • Unstable neural network updates
    • Moving targets during learning
    • Large, high-dimensional state spaces
    • Inefficient use of past experience
    • Slow or unstable convergence
    • Exploration–exploitation trade-off
    • Delayed and sparse rewards
    • Computationally expensive training
    • Need for stabilization mechanisms


### Slide 31: Experience Replay {#slide-31}

[![Lecture 8, slide 31](../assets/slides/reinforcement-learning/slide-031.webp)](../assets/slides/reinforcement-learning/slide-031.webp)

??? note "Extracted slide text (slide 31)"

    Experience Replay
    • Experience Replay: storing agent's experiences at each time step in the replay memory from which
    agent can retrieve them to update its learning algorithms.
    • Sampling from Memory: To update the Q-values or the parameters of a Q-network, the algorithm
    randomly samples a batch of experiences from the memory.
    • Learning from Experience: Each sampled experience is used to perform a learning update, for example,
    to compute the target Q-values for training the neural network.


### Slide 32: Slide 32 {#slide-32}

[![Lecture 8, slide 32](../assets/slides/reinforcement-learning/slide-032.webp)](../assets/slides/reinforcement-learning/slide-032.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 33: Slide 33 {#slide-33}

[![Lecture 8, slide 33](../assets/slides/reinforcement-learning/slide-033.webp)](../assets/slides/reinforcement-learning/slide-033.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 34: Example: Cart Pole Balancing {#slide-34}

[![Lecture 8, slide 34](../assets/slides/reinforcement-learning/slide-034.webp)](../assets/slides/reinforcement-learning/slide-034.webp)

??? note "Extracted slide text (slide 34)"

    Example: Cart Pole Balancing
    • Simulation of a pole attached by a hinge to a cart, which
    moves along a frictionless track.
    • The system is inherently unstable.
    • Objective:
    • Prevent the pole from falling over by by moving the cart
    it left or right.
    • Environment:
    • Cart, pole, track, laws of physics that govern their
    movements
    • Limitations:
    • The cart can move only horizontally (left or right), and
    • The pole is attached to the cart such that it can rotate
    around its base point.


### Slide 35: Example: Cart Pole Balancing {#slide-35}

[![Lecture 8, slide 35](../assets/slides/reinforcement-learning/slide-035.webp)](../assets/slides/reinforcement-learning/slide-035.webp)

??? note "Extracted slide text (slide 35)"

    Example: Cart Pole Balancing
    1.States:
    1. Position of the cart on the track.
    2. Velocity of the cart.
    3. Angle of the pole with the vertical.
    4. Angular velocity of the pole’s tip.
    2.Actions: Agent decides to push the cart to the left or to the right.
    3.Rewards:
    • Agent receives reward for each time step pole remains upright
    • Agent may receive a penalty if pole falls over beyond certain angle
    from the vertical, or if cart moves too far from the track center
    4. Learning: Agent learns a policy—mapping states to actions—that
    maximizes cumulative reward over time by trial and error.


### Slide 36: Example: Cart Pole Balancing {#slide-36}

[![Lecture 8, slide 36](../assets/slides/reinforcement-learning/slide-036.webp)](../assets/slides/reinforcement-learning/slide-036.webp)

??? note "Extracted slide text (slide 36)"

    Example: Cart Pole Balancing
    Practical rules:
    • A pole is attached by an un-actuated joint to a
    cart, which moves along a frictionless track.
    • The system is controlled by applying a force of +1
    or -1 to the cart.
    • The pendulum starts upright, and the goal is to
    prevent it from falling over.
    • A reward of +1 is provided for every timestep that
    the pole remains upright.
    • The episode ends when the pole is more than 15
    degrees from vertical, or the cart moves more
    than 2.4 units from the center.


### Slide 37: Cart Pole Balancing: The Supervised Learning Solution {#slide-37}

[![Lecture 8, slide 37](../assets/slides/reinforcement-learning/slide-037.webp)](../assets/slides/reinforcement-learning/slide-037.webp)

??? note "Extracted slide text (slide 37)"

    Cart Pole Balancing: The Supervised Learning Solution


### Slide 38: Example: Cart Pole Balancing {#slide-38}

[![Lecture 8, slide 38](../assets/slides/reinforcement-learning/slide-038.webp)](../assets/slides/reinforcement-learning/slide-038.webp)

??? note "Extracted slide text (slide 38)"

    Example: Cart Pole Balancing
    • Q-Value Update Rule: The Q-value for a state-action pair is updated
    using the formula:


### Slide 39: Example: Cart Pole {#slide-39}

[![Lecture 8, slide 39](../assets/slides/reinforcement-learning/slide-039.webp)](../assets/slides/reinforcement-learning/slide-039.webp)

??? note "Extracted slide text (slide 39)"

    Example: Cart Pole
    Balancing
    • DQN combines Q-learning with deep learning.
    • We get rid of Q-table and use neural networks instead
    to approximate the action-value function(Q(s, a)).
    • States are passed to the network, and as an output, we
    receive the estimated Q-values for each action.
    • Loss function is evaluated using:


### Slide 40: Example: Cart Pole Balancing {#slide-40}

[![Lecture 8, slide 40](../assets/slides/reinforcement-learning/slide-040.webp)](../assets/slides/reinforcement-learning/slide-040.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 41: Example: Cart Pole Balancing {#slide-41}

[![Lecture 8, slide 41](../assets/slides/reinforcement-learning/slide-041.webp)](../assets/slides/reinforcement-learning/slide-041.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 42: Slide 42 {#slide-42}

[![Lecture 8, slide 42](../assets/slides/reinforcement-learning/slide-042.webp)](../assets/slides/reinforcement-learning/slide-042.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 43: Why is this {#slide-43}

[![Lecture 8, slide 43](../assets/slides/reinforcement-learning/slide-043.webp)](../assets/slides/reinforcement-learning/slide-043.webp)

??? note "Extracted slide text (slide 43)"

    Why is this
    difficult?
    • Size of Search Space:
    • On average, 35 moves are possible, leading to a combinatorial
    explosion.
    • Non-deterministic
    • Make same move twice, the opponent might not do the same thing
    • Rewards also stochastic (opponent does or doesn’t take your piece)
    • Temporal credit assignment problem
    • Did we get the reward because of this move?
    • Or because we made good decisions in the past?
    • Exploration-exploitation trade-off
    • If we found a good opening, should we use this?
    • Or should we try other things, hoping for something better?


### Slide 44: Why is this {#slide-44}

[![Lecture 8, slide 44](../assets/slides/reinforcement-learning/slide-044.webp)](../assets/slides/reinforcement-learning/slide-044.webp)

??? note "Extracted slide text (slide 44)"

    Why is this
    difficult?
    • Delayed and Sparse Rewards:
    • Rewards (such as capturing an opponent's piece or achieving
    checkmate) are delayed and may result from preceding moves.
    • Delayed feedback makes it hard to pinpoint which moves were most
    responsible for the outcome.
    • Non-Uniformity of the Decision Process:
    • Different phases of the game (opening, middle game, endgame)
    require different strategies and tactics.
    • Agent must adapt its policy according to game stage, which is
    challenging given varying dynamics and piece strengths in each stage.
    • Computational Demands:
    • Requires high computational resources to simulate enough games and
    moves for learning process to converge to a strong playing strategy.


### Slide 45: Example: Chess Game {#slide-45}

[![Lecture 8, slide 45](../assets/slides/reinforcement-learning/slide-045.webp)](../assets/slides/reinforcement-learning/slide-045.webp)

??? note "Extracted slide text (slide 45)"

    Example: Chess Game
    • States are valid states of the chess board
    • Actions at a given time are valid possible moves
    • Positive rewards for taking pieces, negative rewards for losing them


### Slide 46: Example: Chess Game {#slide-46}

[![Lecture 8, slide 46](../assets/slides/reinforcement-learning/slide-046.webp)](../assets/slides/reinforcement-learning/slide-046.webp)

??? note "Extracted slide text (slide 46)"

    Example: Chess Game
    • States are valid states of the chess board
    • Actions at a given time are valid possible moves
    • Positive rewards for taking pieces, negative rewards for losing them


### Slide 47: Example: Chess Game {#slide-47}

[![Lecture 8, slide 47](../assets/slides/reinforcement-learning/slide-047.webp)](../assets/slides/reinforcement-learning/slide-047.webp)

??? note "Extracted slide text (slide 47)"

    Example: Chess Game
    • State space is represented by the positions of all pieces on the board. Each
    unique configuration is a different state.
    • Actions correspond to all the legal moves available from a given board state.
    • Total Reward: Win, loss, or draw at the end of the game.
    • Intermediate reward: given for advantageous moves such as capturing pieces or
    achieving a favorable position.


### Slide 48: Example: Chess Game {#slide-48}

[![Lecture 8, slide 48](../assets/slides/reinforcement-learning/slide-048.webp)](../assets/slides/reinforcement-learning/slide-048.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 49: Example: Chess Game {#slide-49}

[![Lecture 8, slide 49](../assets/slides/reinforcement-learning/slide-049.webp)](../assets/slides/reinforcement-learning/slide-049.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 50: Slide 50 {#slide-50}

[![Lecture 8, slide 50](../assets/slides/reinforcement-learning/slide-050.webp)](../assets/slides/reinforcement-learning/slide-050.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 51: RL for Autonomous Vehicle Driving {#slide-51}

[![Lecture 8, slide 51](../assets/slides/reinforcement-learning/slide-051.webp)](../assets/slides/reinforcement-learning/slide-051.webp)

??? note "Extracted slide text (slide 51)"

    RL for Autonomous Vehicle Driving
    1.Environment Setup:
    • State Representation: vehicle's current speed, GPS location, surrounding environmental
    conditions, traffic conditions, positions of nearby vehicles and pedestrians, and sensor data.
    • Action Space: accelerating, braking, steering, changing lanes, and adjusting vehicle’s speed.
    2.Reward Function Design:
    • Immediate and Cumulative Rewards: positive rewards given for maintaining safe distances from
    other vehicles; negative rewards are assigned for traffic law violations or abrupt maneuvers.
    • Long-Term Objectives: fuel efficiency, minimizing travel time, or maximizing ride smoothness.


### Slide 52: RL for Autonomous Vehicle Driving {#slide-52}

[![Lecture 8, slide 52](../assets/slides/reinforcement-learning/slide-052.webp)](../assets/slides/reinforcement-learning/slide-052.webp)

??? note "Extracted slide text (slide 52)"

    RL for Autonomous Vehicle Driving
    3. Learning and Adaptation:
    • Policy Learning: vehicle learns which actions yield the best outcomes in various driving scenarios.
    • Adaptation: adapt driving strategy to changes in traffic patterns, road conditions, and weather.
    4.Exploration vs. Exploitation:
    • Exploration: explore driving styles and maneuvers for understanding of driving environment.
    • Exploitation: rely on best-known strategies to navigate its environment effectively and safely.


### Slide 53: Hybrid RL for {#slide-53}

[![Lecture 8, slide 53](../assets/slides/reinforcement-learning/slide-053.webp)](../assets/slides/reinforcement-learning/slide-053.webp)

??? note "Extracted slide text (slide 53)"

    Hybrid RL for
    Autonomous
    Vehicle
    Driving


### Slide 54: Slide 54 {#slide-54}

[![Lecture 8, slide 54](../assets/slides/reinforcement-learning/slide-054.webp)](../assets/slides/reinforcement-learning/slide-054.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 55: Solving Obstacle Avoidance Task in Robotics {#slide-55}

[![Lecture 8, slide 55](../assets/slides/reinforcement-learning/slide-055.webp)](../assets/slides/reinforcement-learning/slide-055.webp)

??? note "Extracted slide text (slide 55)"

    Solving Obstacle Avoidance Task in Robotics
    1.Understanding the Environment:
    • Sensory Inputs: Data from sensors serve as state input,
    providing real-time information about surroundings.
    • State: robot’s position, position of nearby obstacles,
    robot’s speed and orientation relative to obstacles.
    2.Defining Actions and Rewards:
    • Action Space: moving forward, turning left, turning
    right, speeding up, or slowing down.
    • Reward Structure:
    • Positive rewards for successfully navigating towards
    a goal without collisions
    • Negative rewards for hitting obstacles or making
    inefficient movements.


### Slide 56: Solving Obstacle Avoidance Task in Robotics {#slide-56}

[![Lecture 8, slide 56](../assets/slides/reinforcement-learning/slide-056.webp)](../assets/slides/reinforcement-learning/slide-056.webp)

??? note "Extracted slide text (slide 56)"

    Solving Obstacle Avoidance Task in Robotics
    3. Learning to Navigate:
    • Trial and Error: robot tries different
    actions to learn which ones lead to
    successful navigation. Robot learns from
    outcomes of its actions, guided by the
    reward signals.
    • Policy: guides robot in making decisions
    that maximizes cumulative rewards (avoid
    obstacles while reaching its destination).
    4.Adaptive Strategies:
    • Robots can adapt their navigation
    strategies dynamically as environment
    changes or new obstacles are detected.


### Slide 57: Solving Line Following Task in Robotics {#slide-57}

[![Lecture 8, slide 57](../assets/slides/reinforcement-learning/slide-057.webp)](../assets/slides/reinforcement-learning/slide-057.webp)

??? note "Extracted slide text (slide 57)"

    Solving Line Following Task in Robotics
    1.Setting Up the Environment:
    • State Representation: robot's sensors' readings, robot’s speed
    and angle relative to the line.
    • Action Space: speed of wheels, changing direction (turning left
    or right), or adjusting robot's alignment to the line.
    2.Defining the Reward Function:
    • Immediate Reward:
    • Positive reward for every timestep that robot stays on line.
    • Negative reward if it deviates from the line.
    • Penalties for excessive steering actions or for not
    maintaining a consistent speed.
    • Long-Term Goals: Smoothness of the line following and the
    speed at which the line is followed, encouraging the robot to
    follow the line quickly and accuratel.


### Slide 58: Solving Line Following Task in Robotics {#slide-58}

[![Lecture 8, slide 58](../assets/slides/reinforcement-learning/slide-058.webp)](../assets/slides/reinforcement-learning/slide-058.webp)

??? note "Extracted slide text (slide 58)"

    Solving Line Following Task in Robotics
    3.Learning and Optimization:
    • Learning Policy: best actions to take from
    various states to maintain alignment with
    the line that maximizes cumulative reward.
    • Feedback Loop: Adjusts actions based on
    feedback from environment, improving
    robot’s line-following capabilities over time.
    4.Exploration vs. Exploitation:
    • Exploration: Explore various ways of
    following the line
    • Exploitation: Exploits its knowledge to
    follow line more consistently and efficiently


### Slide 59: Slide 59 {#slide-59}

[![Lecture 8, slide 59](../assets/slides/reinforcement-learning/slide-059.webp)](../assets/slides/reinforcement-learning/slide-059.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 60: Solving Maze Exploration Task in Robotics {#slide-60}

[![Lecture 8, slide 60](../assets/slides/reinforcement-learning/slide-060.webp)](../assets/slides/reinforcement-learning/slide-060.webp)

??? note "Extracted slide text (slide 60)"

    Solving Maze Exploration Task in Robotics
    1.Environment Setup:
    • State Representation: robot's current location,
    layout of maze, sensory inputs.
    • Action Space: moving in different directions (e.g.,
    forward, backward, turn left, turn right) based on
    the robot's capabilities.
    2.Defining the Reward Function:
    • Immediate Rewards:
    • Small negative reward for each movement to
    encourage efficiency (minimizing number of
    moves).
    • Large positive reward when goal is reached
    • Penalties: hitting walls or returning to previously
    visited locations.


### Slide 61: Solving Maze Exploration Task in Robotics {#slide-61}

[![Lecture 8, slide 61](../assets/slides/reinforcement-learning/slide-061.webp)](../assets/slides/reinforcement-learning/slide-061.webp)

??? note "Extracted slide text (slide 61)"

    Solving Maze Exploration Task in Robotics
    3. Learning Process:
    • Exploration vs. Exploitation:
    • Exploration to gather information about the maze.
    • Exploitation, using known paths and strategies to
    navigate more efficiently.
    • Policy Development: uses rewards and penalties to
    guide robot's decisions in choosing actions based on
    current state.
    4.Q-Learning and Deep RL:
    • Q-Learning: A table to store Q-values (expected future
    rewards) for each state-action pair. Robot updates these
    values as it learns from interactions with the maze.
    • Neural network approximates Q-values, enabling the
    robot to make decisions from sensory inputs.


### Slide 62: Slide 62 {#slide-62}

[![Lecture 8, slide 62](../assets/slides/reinforcement-learning/slide-062.webp)](../assets/slides/reinforcement-learning/slide-062.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 63: Personalized Recommendations {#slide-63}

[![Lecture 8, slide 63](../assets/slides/reinforcement-learning/slide-063.webp)](../assets/slides/reinforcement-learning/slide-063.webp)

??? note "Extracted slide text (slide 63)"

    Personalized Recommendations
    • Dynamic Learning Environment:
    • State: user's profile (demographic data, preferences), user's historical interactions
    (previously viewed, liked, or purchased items), current context or session details.
    • Action: set of items that could be recommended to the user.
    • Reward: user engagement metrics such as click-through rates, watch time, likes,
    shares, or direct feedback. A positive interaction with a recommended item
    results in a higher reward.


### Slide 64: Personalized Recommendations {#slide-64}

[![Lecture 8, slide 64](../assets/slides/reinforcement-learning/slide-064.webp)](../assets/slides/reinforcement-learning/slide-064.webp)

??? note "Extracted slide text (slide 64)"

    Personalized Recommendations
    • Personalization Through Continuous
    Interaction:
    • Interaction Loop: RL agent receives
    feedback through rewards and updates
    its policy to improve future
    recommendations.
    • Long-Term Engagement: maximizing
    cumulative rewards, such as keeping
    users engaged over long term, rather
    than optimizing for immediate clicks.


### Slide 65: Personalized Recommendations {#slide-65}

[![Lecture 8, slide 65](../assets/slides/reinforcement-learning/slide-065.webp)](../assets/slides/reinforcement-learning/slide-065.webp)

??? note "Extracted slide text (slide 65)"

    Personalized Recommendations
    • Exploration vs. Exploitation:
    • Exploration: Agent explores by
    recommending a diverse or
    unexpected set of items to learn
    more about the user's preferences.
    • Exploitation: system exploits
    knowledge about user's preferences
    to recommend items that the user is
    more likely to engage with.


### Slide 66: Example {#slide-66}

[![Lecture 8, slide 66](../assets/slides/reinforcement-learning/slide-066.webp)](../assets/slides/reinforcement-learning/slide-066.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 67: Slide 67 {#slide-67}

[![Lecture 8, slide 67](../assets/slides/reinforcement-learning/slide-067.webp)](../assets/slides/reinforcement-learning/slide-067.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 68: Financial Trading {#slide-68}

[![Lecture 8, slide 68](../assets/slides/reinforcement-learning/slide-068.webp)](../assets/slides/reinforcement-learning/slide-068.webp)

??? note "Extracted slide text (slide 68)"

    Financial Trading
    Strategies
    • Defining the Environment:
    • State: historical prices, technical
    indicators, market sentiment data,
    macroeconomic variables, etc.
    • Action: buying, selling, or holding
    financial instruments.
    • Reward: profit or loss over time step,
    risk-adjusted returns, or other financial
    metrics like Sharpe Ratio.


### Slide 69: Financial Trading {#slide-69}

[![Lecture 8, slide 69](../assets/slides/reinforcement-learning/slide-069.webp)](../assets/slides/reinforcement-learning/slide-069.webp)

??? note "Extracted slide text (slide 69)"

    Financial Trading
    Strategies
    • Learning and Adaptation:
    • Agent Training: Agent learns from
    historical data, trying different actions in
    given states and learning from the
    outcomes. Trial-and-error allows the
    agent to refine its strategies over time.
    • Policy Optimization: Over multiple
    episodes of training, the agent improves
    its policy (strategy) to maximize
    cumulative rewards (maximizing returns
    or minimizing risks).


### Slide 70: Financial Trading {#slide-70}

[![Lecture 8, slide 70](../assets/slides/reinforcement-learning/slide-070.webp)](../assets/slides/reinforcement-learning/slide-070.webp)

??? note "Extracted slide text (slide 70)"

    Financial Trading
    Strategies
    • Exploration vs. Exploitation:
    • Exploration: In early training phases, the
    agent explores various trading actions to
    discover profitable strategies that might
    not be immediately obvious.
    • Exploitation: As the agent learns more
    about the market dynamics, it starts
    exploiting the strategies that have
    historically yielded the best rewards.


### Slide 71: Financial Trading using RL in Python {#slide-71}

[![Lecture 8, slide 71](../assets/slides/reinforcement-learning/slide-071.webp)](../assets/slides/reinforcement-learning/slide-071.webp)

??? note "Extracted slide text (slide 71)"

    Financial Trading using RL in Python


### Slide 72: Financial Trading using RL in Python {#slide-72}

[![Lecture 8, slide 72](../assets/slides/reinforcement-learning/slide-072.webp)](../assets/slides/reinforcement-learning/slide-072.webp)

??? note "Extracted slide text (slide 72)"

    Financial Trading using RL in Python


### Slide 73: Financial Trading using RL in Python {#slide-73}

[![Lecture 8, slide 73](../assets/slides/reinforcement-learning/slide-073.webp)](../assets/slides/reinforcement-learning/slide-073.webp)

??? note "Extracted slide text (slide 73)"

    Financial Trading using RL in Python


### Slide 74: Slide 74 {#slide-74}

[![Lecture 8, slide 74](../assets/slides/reinforcement-learning/slide-074.webp)](../assets/slides/reinforcement-learning/slide-074.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 75: Slide 75 {#slide-75}

[![Lecture 8, slide 75](../assets/slides/reinforcement-learning/slide-075.webp)](../assets/slides/reinforcement-learning/slide-075.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*


### Slide 76: Questions {#slide-76}

[![Lecture 8, slide 76](../assets/slides/reinforcement-learning/slide-076.webp)](../assets/slides/reinforcement-learning/slide-076.webp)

*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*

