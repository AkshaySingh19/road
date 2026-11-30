---
title: "Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control"
author: "Avi, Harshita Singh"
date: "November 2026"
---


# Abstract

Traffic signal control in urban networks is inherently coupled: the green phase chosen at one intersection changes the arrival pattern, queue length and spillback risk at its neighbours. Treating each junction as an independent reinforcement-learning (RL) agent with a purely local, queue-based reward ignores the interaction that propagates congestion. We formulate the network of signals as a decentralised partially observable multi-agent decision problem and evaluate a *lightweight integration of established components*: a shared-parameter Double Deep Q-Network (Double DQN) in which each agent observes a compact summary of four adjacent signals, receives a composite local penalty combining queue, stops, lane balance and downstream spillback, and is trained with that penalty blended with the mean local penalty of its neighbours. The contribution is the specific penalty composition and its systematic evaluation, **not a new learning algorithm**. We evaluate the controller in SUMO on a 2x2 signalised grid under low, medium, high and surge demand against Webster fixed-time, actuated control, Max Pressure and an independent DQN (IDQN), together with five ablations. Under medium demand the controller attains 46.78 s average waiting time, an 18.93 s (28.8%) point-estimate reduction versus actuated control (raw $p=0.0079$, Bonferroni-adjusted $p=0.063$) and a 9.03 s (16.2%) reduction versus IDQN (raw $p=0.025$, adjusted $p=0.196$); under surge demand it attains 61.57 s, a 32.82 s (34.8%) reduction versus actuated control (raw $p=0.024$, adjusted $p=0.195$) and a non-significant 13.52 s (18.0%) reduction versus a nominal-demand Webster plan (raw $p=0.2862$, Bonferroni-adjusted $p=1.000$). These are exploratory point estimates: no comparison in the eight-comparison family survives correction, and the tests use three evaluation seeds of essentially one trained policy per cell. The advantage is not uniform: the occupancy-difference pressure proxy is better at low demand, and several controllers are statistically indistinguishable at high demand. In a single-seed two-signal demonstration the blended variant lowers green-wave offset error by 12.0% (9.80 s to 8.62 s), raises throughput (503 to 516 vehicles), and records no measured spillback (0.00 versus 0.15), although its mean waiting time is slightly higher (34.82 s versus 32.92 s); this is an existence demonstration of progression-related metrics, not evidence of a delay benefit or of a causal coordination mechanism. Under medium demand the largest point-estimate ablation changes are for neighbour observations, lane balance and spillback; the spillback comparison has the smallest exploratory $p$-value ($p=0.017$), but ablations were declared exploratory and use one training seed, so this is not a confirmatory significance claim; removing reward blending ($\lambda=0$) *reduces* waiting time by 1.0%. With three evaluation seeds per controller, an outcome-selected family of eight primary comparisons, and Bonferroni adjustment, none of the headline differences remains significant at the 0.05 level (smallest adjusted $p=0.063$); an outcome-independent 16-comparison family is also reported. Effect sizes are unstable at $n=3$ (Hedges' $g$ is given alongside Cohen's $d$). Waiting time counts completed trips only and completion counts were not retained, so a censoring explanation cannot be excluded. All metrics are motor-vehicle measures; pedestrians, cyclists, transit users and other road users are outside the scope.

**Keywords:** traffic signal control, multi-agent reinforcement learning, Double DQN, reward shaping, coordination, SUMO.

# I. INTRODUCTION

Urban road congestion wastes time, fuel and increases emissions. Traffic signals are the cheapest lever available to traffic managers, yet most deployed controllers follow fixed plans or simple vehicle-actuated rules that cannot adapt to day-to-day demand fluctuations or to the coupling between adjacent intersections. A green phase that drains one approach can send a platoon into a downstream queue with no storage space, creating *spillback* that blocks the upstream junction in turn. A controller that optimises a single junction in isolation can therefore move congestion rather than remove it.

Reinforcement learning has achieved broad success in control, of which deep Q-networks are a prominent example [1]. In traffic signal control specifically, both single-intersection and network-level formulations have been studied [2, 3], and multi-agent formulations have been applied to networks of signals [4, 5]. A recurring design choice is the reward: most RL traffic controllers minimise a local queue or delay measure. This is attractive because it is cheap to compute from loop-detector data, but it provides no explicit incentive for *fairness* between approaches or for keeping downstream lanes clear. Similarly, a controller that sees only its own queues cannot anticipate an arriving platoon or align its green phase with the next signal.

This paper asks whether a *simple* shared Double DQN with a carefully composed local penalty and a small one-hop neighbour message exhibits progression- and spillback-related differences on a small grid. We do **not** establish a causal coordination mechanism: the neighbour and lane-balance ablations are not significant, the no-blending variant is marginally better pooled, and the two-signal demonstration is a single-seed existence test. We present the work as an integration of components that are individually established in the literature, not as a novel algorithm. The contributions are:

1. A **decentralised multi-agent formulation** in which each junction is an agent that chooses its next green phase every five seconds, observes a fixed-size neighbourhood of four adjacent signals, and acts independently at execution time. The use of neighbouring agents' state in the observation follows the parameter-shared multi-agent pattern of MA2C [4].
2. A **composite local penalty** that combines queue, stops, lane-level fairness and normalised downstream spillback, plus a neighbour-penalty blending term with weight $\lambda$. This blending is the one-hop, uniformly weighted restriction of the spatially discounted neighbour reward introduced by MA2C [4]; our contribution is the particular penalty composition and its interaction with that term, not the blending mechanism itself.
3. A **shared-parameter Double DQN learner** (two 128-unit hidden layers, Huber loss, hard target updates) trained once for all intersections. Parameter sharing and Double DQN are both established techniques [6, 4]; using them together keeps the parameter count independent of the number of junctions.
4. A **systematic experimental study under a scaled protocol** in SUMO comprising four demand scenarios, four baselines, five ablations, a two-signal coordination demonstration, statistical significance tests with multiplicity adjustment, and an explicit list of protocol deviations and their inferential consequences.

The remainder of the paper is organised as follows. Section 2 reviews prior work. Section 3 states the problem formulation, Section 4 presents the proposed method. Section 5 describes the experimental setup, Section 6 reports results, Section 7 discusses limitations, and Section 8 concludes.

# II. RELATED WORK

## A. Classical and model-based signal control

Webster's formula [7] remains the canonical fixed-time benchmark: the cycle length $C_0=(1.5L+5)/(1-Y)$ is computed from the lost time $L$ and the sum of critical flow ratios $Y$, and green time is split in proportion to those ratios. It is simple and robust but assumes stationary demand; a fixed plan cannot respond to the surge scenario studied here. Vehicle-actuated controllers improve on this by extending or terminating green based on detector occupancy, but they still optimise one junction at a time. Max Pressure control [8] is the notable exception: it selects the phase with the largest difference between upstream and downstream pressure. Varaiya defines that pressure from queue counts multiplied by turn ratios and saturation flow; **in our implementation, detector lane occupancy is used as a detector-level proxy for this queue/pressure variable**, without turn-ratio or saturation-flow weighting and without a calibrated occupancy-to-count mapping. The baseline is therefore an occupancy-difference rule rather than a verified implementation of Varaiya's algorithm, and every comparison against it is a comparison against that proxy. Its reliance on accurate measurements on every lane makes it a strong rule-based comparator and an inspiration for the spillback term of our reward.

## B. Reinforcement learning for signal control

Early RL work on traffic signals used tabular and linear-function-approximation Q-learning, including multi-agent control [2, 3]. Architectures such as the DQN [1] were subsequently adapted to lane-level occupancy and queue representations; we do not claim priority for that adaptation. Double DQN [6] reduces the overestimation bias of standard DQN by decoupling action selection from value evaluation; we adopt it because signal-control penalties are noisy and biased value estimates can produce unstable phase switching. Pressure-aware deep RL has been studied in PressLight [9], which learns a max-pressure-inspired reward for arterial coordination, and fairness-aware deep RL signal control has been studied by Li et al. [10]. Neither is combined with the particular penalty composition evaluated here, and both are distinct from the lightweight detector configuration used in this study. We do not claim that deep Q-learning was first applied to traffic signals.

## C. Multi-agent coordination

Independent Q-learning (IQL, also denoted independent DQN or IDQN in this paper) [11] lets each agent learn its own value function while treating other agents as part of the environment. It is a natural baseline but suffers from non-stationarity. Parameter-sharing algorithms such as MA2C and IA2C [4] address scalability and were studied in the publicly available `deeprl_signal_control` repository [12]. MA2C augments the state with a fingerprint of neighbouring agents' policies and uses a spatially discounted neighbour/global reward (Chu et al., Eq. 9, with discount factor $\alpha=0.75$); on the authors' Monaco and 5x5-grid benchmarks it outperformed greedy control. MPLight [5] incorporates max-pressure into a parameter-shared deep RL agent and demonstrated city-scale deployment. More recent work enriches the state with pressure and demand features [13], adds cooperative objectives [14], or learns pressure-aware rewards [9]. Graph-based cooperation such as CoLight [15] learns network-level policies with attention over neighbouring signals, and fairness-aware multi-agent rewards have been studied in adjacent settings [16]; both belong to categories (ii) and (iii) of the gap statement below and are not reproduced by the lightweight four-slot observation used here.

**Research gap.** Within the methods enumerated above, prior work either (i) uses a local queue/delay reward with limited or no explicit fairness and spillback terms, (ii) learns a pressure-based reward without the fairness term, or (iii) requires sophisticated architectures and policy fingerprints that are harder to reproduce with a lightweight detector configuration. We therefore ask a narrower question: does a *simple* shared Double DQN with a composed local penalty and a one-hop neighbour message exhibit coordination-related behaviour on a small grid? We test this with ablations that remove each component separately. This gap statement is bounded to the cited set; we make no claim of absolute priority or of an empty literature.

# III. PROBLEM FORMULATION

## A. Multi-agent decision model

We model $N$ signalised intersections as a decentralised partially observable Markov decision process. At each decision step $t$ every agent $i \in \{1,\ldots,N\}$ receives an observation $o_i^t$, selects an action $a_i^t$, and after the environment advances receives a penalty $r_i^t \le 0$. Agents act simultaneously and independently: execution requires no controller-to-controller communication beyond the neighbour observations, which are assumed available through local detectors or a short-range message (Section 3.2). The learning objective is to **maximise** the discounted return

$$ J = \mathbb{E}\Big[\sum_{t} \sum_{i=1}^{N} \gamma^{t}\, r_i^t \Big], $$

where $\gamma \in (0,1)$. Because each $r_i^t$ is a negative penalty, maximising $J$ is equivalent to minimising the accumulated penalty, which is a surrogate for network-wide motor-vehicle delay only. **The objective and every metric in this paper concern motor-vehicle delay only**; the scope and the mechanisms affecting excluded road users are stated in Section 7.

## B. Observation

The observation of agent $i$ is

$$
o_i = \big[\, \mathbf{1}[\text{phase}],\; g_i/g_{\max},\; x_i,\; d_i,\; u_i,\; m_{i1},\ldots,m_{iK} \,\big],
$$

where $\mathbf{1}[\text{phase}]$ is a two-element one-hot vector (north--south or east--west green), $g_i/g_{\max}$ is the elapsed green normalised by the maximum green, $x_i \in [0,1]^{L_i}$ and $d_i \in [0,1]^{L_i}$ are the halting ratios and densities of the $L_i$ incoming lanes, and $u_i \in [0,1]^{M_i}$ is the occupancy of the $M_i$ outgoing lanes. The last part consists of $K=4$ fixed neighbour slots

$$ m_{ij} = [\,\text{present},\; \mathbf{1}[\text{phase}_j],\; g_j/g_{\max},\; \bar{x}_j \,], $$

that is, a presence flag, the neighbour's phase one-hot, its normalised elapsed green and its mean halting ratio. Missing neighbours are zero-filled and masked by the presence flag, so the same network handles boundary and interior junctions. In the grid experiments each junction has eight incoming and eight outgoing lanes, giving an observation dimension of $2+1+16+8+4\times5 = 47$.

Table A maps each observation field to its assumed source and cadence. Fields marked *simulated* are simulator state that a physical deployment would need to obtain from detectors or a message; they are not claimed to be directly measurable hardware outputs. The decision/message cadence equals the action interval $\Delta t = 5$ s. We assume zero latency and no message loss in the main experiments; no latency or packet-loss sensitivity study was run. Section 7 revisits this assumption, and the no-neighbour ablation A1 serves as the local-only fallback, but its medium-demand comparison is not significant ($p=0.059$), so the value of the neighbour message is not established independently of the ideal-communication premise.

## C. Action and signal timing

The action $a_i \in \{0,1\}$ selects the *next* green: $0$ = north--south, $1$ = east--west. A decision is taken every $\Delta t = 5$ s. Before switching, a 3 s yellow interval is inserted. A green phase must last at least 10 s and is forced to end after 60 s. These constraints are enforced in the environment, so the learner cannot select unsafe phase durations.

## D. Composite reward, fully specified

Let $x_{i\ell}$ be the halting ratio of incoming lane $\ell$ of junction $i$, $n^{\mathrm{m\to h}}_{i}$ the number of moving-to-halted transitions observed on the incoming lanes during the last decision interval, and $u_{ij}$ the occupancy of outgoing lane $j$. We define

$$
Q_i = \frac{1}{L_i}\sum_{\ell} x_{i\ell}, \qquad
S_i = \frac{n^{\mathrm{m\to h}}_{i}}{C_i}, \qquad
F_i = \operatorname{std}_{\ell}(x_{i\ell}), \qquad
B_i = \frac{1}{M_i}\sum_{j}\frac{\max(0, u_{ij}-\theta)}{(1-\theta)},
$$

with spillback threshold $\theta = 0.6$ and $C_i$ the total storage capacity (maximum number of queued vehicles) over the incoming lanes of junction $i$. With this normalisation $Q_i, u_{ij} \in [0,1]$ and $S_i \in [0,1]$ by construction; $F_i \in [0,0.5]$ because it is the standard deviation of quantities bounded in $[0,1]$. The local penalty is the weighted sum

$$
r_i = -\big( w_Q Q_i + w_S S_i + w_F F_i + w_B B_i \big),
$$

with $(w_Q,w_S,w_F,w_B)=(1.0,\,0.5,\,0.25,\,0.5)$. The weights are heuristic: the queue term is the primary proxy for vehicle delay and is given unit weight; stops are a secondary delay proxy at half weight; lane balance is deliberately smaller because it is a secondary regularity rather than an efficiency objective; spillback receives half weight to make downstream storage an explicit but not dominant concern. We did **not** run a weight-sensitivity sweep: the composition is one tested configuration, not a validated optimum, and the weights are not claimed to be optimal.

Two definitional points deserve emphasis. First, $F_i$ is computed across *lanes*, which in this network are the detector-level units corresponding to approach groups; it is a **lane-balance regulariser** and a detector-level proxy, not a demonstrated equity outcome; a true movement-level fairness definition (e.g., per-turning-movement waiting time) was not evaluated, and no distributional benefit for any road-user group is claimed. Second, the reward uses $\theta=0.6$ whereas the evaluation diagnostic in Section 5.3 flags occupancy above $0.9$. The lower reward threshold starts penalising incoming spillback risk before a lane is nearly full, producing a smoother training signal; the higher diagnostic threshold counts only severe spillback events. They are different quantities by design, not a contradiction. If occupancy were interpreted as a space fraction, the 300 m two-lane links and an assumed 5 m effective vehicle length give roughly 36 and 54 stored vehicles per lane at 0.6 and 0.9 respectively; this is an order-of-magnitude illustration only, not a validated occupancy-to-count calibration.

Each agent's training penalty is blended with the mean local penalty of its adjacent signals,

$$
\tilde r_i = (1-\lambda)\, r_i + \lambda\,\frac{1}{|\mathcal{N}_i|}\sum_{j\in\mathcal{N}_i} r_j,
$$

with $\lambda = 0.3$, fixed without a sensitivity sweep. Setting $\lambda=0$ recovers the purely local objective (ablation A4); its medium-demand and pooled waiting-time point estimates are marginally better, so the value of blending is scenario-dependent. **During training the simulator exposes all agents' local penalties $r_j$ to the centralised learner, which forms $\tilde r_i$ as the training target; at execution time the policy uses only $o_i$ and neighbour penalties are not available.** The neighbour message therefore carries state, not rewards, at run time.

**TABLE A — Observation fields, assumed source and cadence**

| Field | Symbol | Assumed source | Cadence / note |
|---|---|---|---|
| Current phase one-hot | $\mathbf{1}[\text{phase}]$ | Local signal controller state | 5 s |
| Normalised elapsed green | $g_i/g_{\max}$ | Local signal controller state | 5 s |
| Halting ratio per incoming lane | $x_i$ | Stop-line detector (occupancy near zero speed) | 5 s aggregate |
| Density per incoming lane | $d_i$ | Detector occupancy (simulated) | 5 s aggregate |
| Occupancy per outgoing lane | $u_i$ | Downstream detector (simulated/assumed available) | 5 s aggregate |
| Neighbour phase / elapsed green / mean halting | $m_{ij}$ | Short-range message from adjacent controller; the upstream-detector proxy is asserted but not derived or validated | 5 s; assumed noiseless, zero-latency |
| Queue / density reward terms | $Q_i, d_i$ | Stop-line detector occupancy and speed (same streams as observation) | 5 s aggregate |
| Stops reward term | $n^{\mathrm{m\to h}}_{i}$ | Simulator state; a physical detector source would require vehicle tracking or dual-loop speed classification | 5 s aggregate; deployment source unresolved |
| Fairness and spillback terms | $F_i, B_i$ | Derived from lane-level halting/occupancy streams; no dedicated hardware | 5 s aggregate |
| Neighbour penalty (training only) | $r_j$ | Centralised learner; not available at execution time | training only |

# IV. METHODOLOGY

## A. Shared Double DQN

All agents share a single action-value network $Q(s,a;\theta)$ implemented as two fully connected layers of 128 rectified linear unit (ReLU) activations followed by a two-unit linear output. Double DQN computes the target with the online network for action selection and the target network for evaluation,

$$
y = r + \gamma\, (1-d)\, Q\big(s', \arg\max_a Q(s',a;\theta); \theta^-\big),
$$

where $\theta^-$ is a copy of $\theta$ refreshed every 500 learning steps. Transitions $(s,a,r,s',d)$ are stored in a replay buffer of 50,000 samples and sampled in mini-batches of 128. The loss is the Huber loss with $\delta=1$, optimised with Adam at learning rate $5\times10^{-4}$; the discount factor is $\gamma=0.95$. Exploration uses linear $\epsilon$-greedy decay from 1.0 to 0.05 over the first 60% of training. Learning starts after 1,000 transitions in the full protocol (500 in the scaled run) and uses two gradient steps per environment step in the scaled run.

Because the parameters are shared, the number of learnable weights is independent of the number of intersections. At execution time each agent computes $a_i=\arg\max_a Q(o_i,a;\theta)$ from its own observation; the neighbour slots are part of $o_i$, so coordination is implicit in the state and the blended training penalty, and no central controller is needed. We emphasise that this concerns **parameter count only**: per-step inference and rollout computation still grow with the number of junctions.

## B. Training procedure

Algorithm 1 summarises one training episode.

```
Algorithm 1  One training episode
input: episode index e, demand schedule, replay buffer B, networks Q and Q^-
(level, ratio, surge) <- schedule(e)
o <- env.reset(seed, level, ratio, surge)
epsilon <- linear_decay(e)
while not done:
  for each agent i: a_i <- epsilon_greedy(Q(o_i), epsilon)
  o', r, done <- env.step(a_1, ..., a_N)
  for each agent i: B.add(o_i, a_i, r_i, o'_i, done)
  if |B| >= learn_start:
    repeat K_grad times: sample mini-batch and take a Double-DQN Huber gradient step
    every T steps: Q^- <- Q
  o <- o'
record SUMO tripinfo metrics
```

For each episode, a demand level, a directional ratio and a surge flag are sampled from a fixed schedule that cycles through the scenarios of Section 5. The environment is reset, the $\epsilon$ schedule is updated, and for every decision step the agents select actions, the environment advances five simulated seconds, and the transitions are stored. Once the replay buffer contains enough samples, mini-batch gradient steps are performed and the target network is refreshed periodically. At the end of the episode, SUMO trip information is used to compute waiting time, travel time, queue, throughput, stops, emissions and coordination error. Evaluation episodes use the learned weights with $\epsilon=0$ on unseen random seeds.

## C. Hyperparameters of the learned controllers

Table B reports the settings used by every learned controller. All settings are taken from the shared configuration; the scaled-run deviations are listed in Section 5.4.

**TABLE B — Learning settings**

| Setting | Value | Applies to |
|---|---|---|
| Network | 2 x 128 ReLU + 2 linear outputs | proposed, all ablations, IDQN (per-junction copies) |
| Loss / optimiser | Huber ($\delta=1$) / Adam | all learned controllers |
| Learning rate | $5\times10^{-4}$ | all learned controllers |
| Discount $\gamma$ | 0.95 | all learned controllers |
| Replay buffer / mini-batch | 50,000 / 128 | all learned controllers |
| Target update | every 500 steps (50 in demo) | proposed, ablations, IDQN |
| $\epsilon$ schedule | 1.0 to 0.05 over first 60% of training | all learned controllers |
| Learning starts after | 1,000 transitions (500 scaled; 100 demo) | all learned controllers |
| Gradient steps per env step | 2 in scaled run | all learned controllers |
| Observation | 47-dim with neighbour slots | proposed, ablations A2--A5 |
| Observation (local only) | 19-dim, no neighbour slots or downstream occupancy | IDQN, ablation A1 |
| Penalty | composite (queue, stops, fairness, spillback) | proposed, ablations A1--A3, A5 |
| Penalty | queue only, $-\bar{x}_i$ | IDQN |
| Blending $\lambda$ | 0.3 (0 for A4) | proposed, ablations except A4 |

IDQN uses one independent network per junction rather than shared parameters; its optimiser, buffer, exploration and update settings are the shared ones in Table B. **A separate tuning budget for IDQN was not recorded, and no tuning sweep for IDQN is reported**; we therefore cannot claim that IDQN was tuned to its best attainable performance. IDQN also differs in observation width (19 versus 47 dimensions), penalty (queue-only versus composite) and parameter sharing, so the IDQN comparison does not isolate the penalty composition. We treat the medium-demand IDQN gap as descriptive and make no causal attribution of it to any single component.

# V. EXPERIMENTAL SETUP

## A. Networks and demand

Experiments use SUMO [17] with the TraCI/libsumo interface. Networks are generated with `netgenerate`: a 2x2 grid for the main results, a 3x3 grid and a 1x5 corridor generated and smoke-tested only, and a two-signal pair for the coordination demo. Links are 300 m long with two lanes per approach and a speed limit of 13.89 m/s. Demand is Poissonian at every entry edge. The original 300/500/700 veh/h per entry were increased to **low = 600**, **medium = 900** and **high = 1200** veh/h per entry, because the original values left the 300 m two-lane grid lightly loaded (queues below one vehicle per lane). Three directional ratios (1:1, 2:1, 3:1) are used during training, and the surge scenario ramps demand from 900 to 1350 veh/h between 35% and 60% of the episode with a 3:1 directional ratio.

## B. Baselines and ablations

We compare against four baselines:

* **Webster fixed-time** — cycle and splits computed from the nominal demand of the scenario; a fixed plan cannot anticipate the surge.
* **SUMO actuated** — built-in actuated control with the same 10 s minimum and 60 s maximum green.
* **Max Pressure** — phase chosen by the difference between incoming and outgoing lane occupancies, an occupancy-difference rule inspired by [8] but not a verified implementation of queue-count pressure (Section 2.1).
* **Independent DQN (IDQN)** — one network per junction, trained on local observations only (no neighbour slots, no downstream occupancy) with a queue-only penalty $-\bar{x}_i$; settings in Table B.

Five ablations isolate the proposed components: **A1** removes neighbour observations; **A2** removes the spillback term; **A3** removes the fairness term; **A4** sets $\lambda=0$; **A5** trains on a single demand level.

## C. Metrics and statistical testing

After a 90 s warm-up (300 s in the full protocol), we record per-vehicle waiting time and travel time, average queue, throughput, stops per vehicle and CO2 emissions from SUMO's tripinfo and HBEFA emissions output. Corridor travel time was requested but is `nan` for all released evaluation rows; it is therefore not reported and no claim is made for it. Two network-level diagnostics are computed: the fraction of time an outgoing lane occupancy exceeds 0.9 (*spillback fraction*) and the mean absolute difference between a signal's green start and the downstream signal's green start shifted by the link travel time (*offset error*, zero for a perfect green wave).

**Independent unit.** The sample units are the three evaluation-seed runs (seeds 101, 102, 103) for each scenario and controller, i.e. repeated evaluations of essentially one trained policy. Training seeds do not enter the tests: the proposed controller and IDQN have two training seeds and each ablation has one, but these are not replicated at the level of the test. The tests therefore describe within-policy run variability only and do **not** support generalisation to the training procedure. We use descriptive language throughout and make no confirmatory controller-comparison claim.

**Multiplicity families.** We report two Bonferroni families. The eight-comparison family covers the proposed controller against Webster, actuated control, Max Pressure and IDQN under medium and surge demand; we acknowledge that it was selected with reference to where a benefit was claimed and is therefore not outcome-independent. The 16-comparison family covers the primary metric across all four scenarios and four baselines with $\alpha_{\text{adj}}=0.05/16=0.003125$. Under the eight-comparison family the smallest adjusted $p$ is 0.063; under the 16-comparison family it is 0.0126 (high demand versus actuated control), but at high demand the proposed controller's point estimate is worse than Webster, A4 and IDQN, so that result does not establish superiority. Both adjustments are reported in Table C. All other comparisons, including the ablations and secondary metrics, are **exploratory** and are not used for significance claims. Welch's unequal-variance $t$-test is used throughout; its estimated degrees of freedom lie between 2.08 and 3.91 for the eight primary comparisons. With three observations per group an exact two-sided permutation test has a resolution floor of $2/\binom{6}{3}=0.10$, so the $p$-values are reported as parametric and approximate at $n=3$, together with leave-one-evaluation-seed-out values. Effect sizes are Cohen's $d$ with a small-sample-corrected Hedges' $g$, and 95% confidence intervals use sample SDs (ddof = 1) and Welch critical values.

**TABLE C — Primary comparisons under both multiplicity families (recomputed from per-seed data)**

| Regime | Comparator | Reduction (s) | 95% CI, ddof=1 (s) | Cohen's $d$ | Hedges' $g$ | Welch df | Raw $p$ | Adj. $p$ (8) | Adj. $p$ (16) | LOO $p$ range |
|---|---|---|---|---|---|---|---|---|---|---|
| Medium | Webster | 0.72 | [-17.29, 18.73] | 0.16 | 0.11 | 2.12 | 0.8848 | 1.000 | 1.000 | [0.278, 0.998] |
| Medium | Actuated | 18.93 | [10.42, 27.44] | 8.03 | 5.24 | 2.47 | 0.0079 | 0.063 | 0.127 | [0.014, 0.130] |
| Medium | Max Pressure | 1.21 | [-8.88, 11.29] | 0.45 | 0.29 | 2.35 | 0.6925 | 1.000 | 1.000 | [0.130, 0.998] |
| Medium | IDQN | 9.03 | [2.34, 15.72] | 4.59 | 3.00 | 2.69 | 0.0245 | 0.196 | 0.392 | [0.034, 0.172] |
| Surge | Webster | 13.52 | [-17.17, 44.21] | 1.23 | 0.81 | 3.91 | 0.2862 | 1.000 | 1.000 | [0.233, 0.503] |
| Surge | Actuated | 32.82 | [7.24, 58.40] | 3.68 | 2.41 | 3.69 | 0.0243 | 0.195 | 0.389 | [0.087, 0.213] |
| Surge | Max Pressure | 9.56 | [-20.41, 39.54] | 1.32 | 0.86 | 2.08 | 0.3124 | 1.000 | 1.000 | [0.220, 0.682] |
| Surge | IDQN | 6.05 | [-19.73, 31.83] | 0.67 | 0.44 | 3.77 | 0.5430 | 1.000 | 1.000 | [0.416, 0.771] |
| High | Webster | -0.39 | [-12.35, 11.56] | -0.10 | -0.07 | 3.05 | 0.9239 | — | 1.000 | [0.148, 0.838] |
| High | Actuated | 26.29 | [18.52, 34.06] | 9.50 | 6.21 | 3.89 | 0.0008 | — | 0.0126 | [0.001, 0.027] |
| High | Max Pressure | -2.13 | [-12.57, 8.32] | -0.62 | -0.40 | 3.29 | 0.5775 | — | 1.000 | [0.450, 0.645] |
| High | IDQN | -2.27 | [-9.39, 4.84] | -0.89 | -0.58 | 4.00 | 0.4249 | — | 1.000 | [0.247, 0.908] |

*Table C: Reductions are comparator minus proposed, so positive values favour the proposed controller. The eight-comparison adjustment applies only to the medium and surge rows; the high-demand rows lie outside that family and are marked with an em dash in that column.* CIs use ddof=1 SDs and Welch critical values; Cohen's $d$ uses the ddof=0 convention of the published summary table and Hedges' $g$ applies the small-sample correction. LOO is the range of $p$-values over the three leave-one-evaluation-seed-out subsets. All values are recomputed from `results/summary.md` per-seed means/SDs and `results/eval.csv`.*

The intervals are substantially wider under the sample-SD convention (for example, medium versus actuated: $[10.42, 27.44]$ rather than $[12.00, 25.87]$), and effect sizes of this magnitude at $n=3$ are numerically unstable rather than population estimates. **No comparison in the eight-comparison family remains significant at the 0.05 level; in the outcome-independent 16-comparison family the only comparison that does is high demand versus actuated control (adjusted $p=0.0126$), a regime in which the proposed controller is worse than Webster, A4 and IDQN.** The leave-one-seed-out values show that some comparisons are sensitive to a single evaluation seed. The secondary metrics are not tested for significance.

## D. Protocols

The full protocol specified for this project uses a 3x3 grid, 3600 s episodes with 300 s warm-up, 300 training episodes, five training seeds and ten evaluation seeds. For the results reported here we use a **scaled protocol** imposed by the available single-CPU budget: 2x2 grid, 900 s episodes with 90 s warm-up, 40 training episodes, two training seeds for the proposed controller and IDQN, one seed per ablation, and three unseen evaluation seeds per scenario. The experiment runner is resumable and stops at a per-call wall-clock budget; the same command is re-run until all models are complete. The two-signal demo uses a shorter schedule: six 600 s training episodes with 60 s warm-up, training seed 0 and evaluation seed 201, and an abbreviated learner (learning starts after 100 transitions, target update every 50 steps). Its exact per-seed records are released as `results_pair/coordination.csv` and `results_pair/timeline_*.csv`.

**TABLE D — Protocol deviations and inferential consequences**

| Deviation from full protocol | Consequence for inference |
|---|---|
| 2x2 grid instead of 3x3 | No evidence about scaling to larger networks; 3x3 and 1x5 were generated and smoke-tested only. |
| 900 s / 90 s warm-up episodes instead of 3600 s / 300 s | Fewer trips per episode; greater sensitivity to warm-up and to the surge ramp window. |
| 40 training episodes instead of 300 | Policies may be under-trained; results describe this budget, not convergence. |
| Two training seeds (proposed, IDQN) and one per ablation; three evaluation seeds | Tests analyse evaluation-seed variability, not training-run variability; pseudoreplication and low power. Ablation seed uncertainty is unquantified. |
| Demand recalibrated from 300/500/700 to 600/900/1200 veh/h | Comparisons are valid only at the reported demand levels. |
| Webster plan uses nominal demand under surge | The 18.0% surge advantage is against an uninformed plan, not a surge-aware fixed-time optimum. |
| NumPy implementation instead of PyTorch | The algorithm is implemented as specified; no separate numerical-validation or cross-implementation study was run, so equivalence to a PyTorch reference is not verified. |
| Reward thresholds $\theta=0.6$ (training) vs $0.9$ (diagnostic) | Different quantities by design (Section 3.4); diagnostic spillback is not the reward signal. |
| Two-signal demo uses abbreviated learner and a single evaluation seed | Demo is an existence demonstration, not an independently replicated test. |

# VI. RESULTS

## A. Main comparison

Table 1 reports the mean waiting time per vehicle for all controllers on each demand scenario. Among the five main controllers, the proposed controller has the lowest waiting-time point estimate under medium (46.78 s) and surge (61.57 s) demand. Under medium demand it improves on actuated control by 28.8% (18.93 s; raw $p=0.0079$, adjusted $p=0.063$) and on IDQN by 16.2% (9.03 s; raw $p=0.025$, adjusted $p=0.196$); neither survives correction. Under surge demand it improves on actuated control by 34.8% (32.82 s; raw $p=0.024$, adjusted $p=0.195$) but not significantly on Webster (18.0%; raw $p=0.2862$, adjusted $p=1.000$), whose plan is deliberately nominal-demand. At low demand the occupancy-difference pressure proxy is best (28.62 s versus 31.83 s for the proposed method), and at high demand Webster (78.76 s), A4 (70.91 s) and IDQN (76.88 s) are at least as good in point estimate as the proposed controller (79.16 s). The evidence therefore does not support a claim of uniform superiority: no comparison in the eight-comparison family survives correction, and the only comparison that survives the outcome-independent 16-comparison family is high demand versus actuated control (adjusted $p=0.0126$), a regime in which the proposed controller is worse than Webster, A4 and IDQN.

| Model | Low | Medium | High | Surge |
|---|---|---|---|---|
| proposed | 31.83 | 46.78 | 79.16 | 61.57 |
| webster | 31.30 | 47.50 | 78.76 | 75.09 |
| actuated | 37.08 | 65.72 | 105.44 | 94.39 |
| max_pressure | 28.62 | 47.99 | 77.03 | 71.13 |
| idqn | 35.76 | 55.81 | 76.88 | 67.62 |

*Table 1: Average waiting time (s/vehicle) by scenario.*

At unadjusted $\alpha=0.05$ the reductions against the actuated controller at medium, high and surge demand and against IDQN at medium demand are nominally significant; differences against Webster and Max Pressure are generally small and non-significant given three evaluation seeds. Under the eight-comparison family (Table C), **no headline difference remains significant** (smallest adjusted $p=0.063$). Under the outcome-independent 16-comparison family, high demand versus actuated control reaches adjusted $p=0.0126$, but that is a regime where the proposed controller is worse than Webster, A4 and IDQN, and the comparison is based on three evaluation seeds of one trained policy. The high-demand comparison against actuated control is exploratory and does not counteract the fact that the proposed controller is worse than Webster, A4 and IDQN there. The confidence intervals in Table C are wide and frequently include zero, so the data are consistent with no difference from Webster or Max Pressure under medium demand and from any baseline except actuated control under surge demand.

Table 2 extends the comparison to the remaining metrics under medium demand. Relative to Webster, the proposed controller has a shorter travel time (151.45 s versus 158.57 s), higher throughput (986.67 versus 934.00 vehicles) and a lower spillback fraction (0.27 versus 0.32), but Webster produces slightly lower CO2 and a marginally smaller offset error. The last row of Table 2 names the best *comparator* for each metric rather than declaring a single best baseline: no one baseline leads every column. In particular, IDQN has the lowest spillback fraction (0.25) among the listed controllers, so the proposed controller does not lead that metric. Gains in throughput and travel time are clearer than gains in delay, but the secondary metrics are not tested for significance.

| Model | Travel time (s) | Queue (veh/lane) | Throughput | Stops/veh | CO2 (kg) | Spillback | Offset error (s) |
|---|---|---|---|---|---|---|---|
| Proposed | 151.45 | 5.36 | 986.67 | 4.09 | 304.93 | 0.27 | 9.01 |
| Webster fixed-time | 158.57 | 5.34 | 934.00 | 5.01 | 297.10 | 0.32 | 8.89 |
| Best comparator (named) | Max Pressure 155.25 | IDQN 5.25 | Max Pressure 959.00 | Actuated 2.63 | Webster 297.10 | IDQN 0.25 | Webster 8.89 |

*Table 2: Secondary metrics under medium demand. The third row reports the best value among the four baselines and names the controller that attains it; it is not a claim about the proposed controller.*

## B. Ablation study

The Max Pressure comparator used in §6.1 is the occupancy-difference proxy described in §2.1, not a verified queue-count implementation of Varaiya's algorithm; the five ablations below are internal to the proposed controller and are unaffected by that proxy. Figure 1 (`results/figures/ablations.png`) and Table 3 quantify the contribution of each component on the pooled sample. Under medium demand, removing neighbour observations (A1) increases waiting time by 33.1% relative to the proposed controller, removing fairness (A3) by 21.7%, and removing spillback (A2) by 11.5%. These are the largest point-estimate changes, but the spillback comparison only has the smallest exploratory $p$-value ($p=0.017$); the neighbour and lane-balance comparisons do not ($p=0.059$ and $p=0.244$). Because ablations were declared exploratory and use one training seed, none of these $p$-values is confirmatory. Setting $\lambda=0$ (A4) **reduces** waiting time by 1.0% under medium demand (46.30 s versus 46.78 s) and is slightly better when all scenarios are pooled, so the value of reward blending is scenario-dependent and is **not** supported as a source of lower waiting time in this run. Training on a single demand level (A5) is also marginally better pooled (53.69 s versus 54.83 s) but worse under medium demand (50.01 s versus 46.78 s). The pooled ordering should therefore not be read as evidence that any component is harmful; it reflects the high-demand regime where A4 and A5 are strongest. All ablations use one training seed, so their uncertainty is not replicated at the training-run level.

| Variant | Waiting time (s) | Change vs. proposed |
|---|---|---|
| Proposed | 54.83 | 0.0% |
| A1 no neighbours | 67.55 | 23.2% |
| A2 no spillback | 59.10 | 7.8% |
| A3 no fairness | 59.20 | 8.0% |
| A4 $\lambda=0$ | 53.55 | -2.3% |
| A5 single demand | 53.69 | -2.1% |

*Table 3: Ablation results (all scenarios pooled).*

Table E reports the medium-demand ablation values alongside the pooled values so that the medium percentages quoted above are checkable against reported numbers.

**TABLE E — Ablation waiting time (s) by scenario**

| Variant | Low | Medium | High | Surge | Pooled |
|---|---|---|---|---|---|
| Proposed | 31.83 | 46.78 | 79.16 | 61.57 | 54.83 |
| A1 no neighbours | 39.24 | 62.28 | 91.50 | 77.18 | 67.55 |
| A2 no spillback | 34.53 | 52.17 | 79.06 | 70.64 | 59.10 |
| A3 no fairness | 31.27 | 56.94 | 82.21 | 66.39 | 59.20 |
| A4 $\lambda=0$ | 31.95 | 46.30 | 70.91 | 65.04 | 53.55 |
| A5 single demand | 30.08 | 50.01 | 74.24 | 60.43 | 53.69 |

*Medium-demand changes versus proposed, from the table: A1 +33.1%, A2 +11.5%, A3 +21.7%, A4 -1.0%, A5 +6.9%. Pooled changes are those in Table 3.*

## C. Coordination demo

On the two-signal pair we compare the proposed controller ($\lambda=0.3$) with the unlinked variant A4 ($\lambda=0$) using the released `results_pair/coordination.csv` artifact (training seed 0, evaluation seed 201; Section 5.4). Table F reports the four quantities exactly as released.

**TABLE F — Two-signal demo (released artifact)**

| Quantity | Proposed ($\lambda=0.3$) | A4 ($\lambda=0$) |
|---|---|---|
| Mean waiting time (s) | 34.82 | 32.92 |
| Throughput (vehicles) | 516 | 503 |
| Spillback fraction | 0.00 | 0.15 |
| Offset error (s) | 8.62 | 9.80 |

The linked controller lowers the green-wave offset error from 9.80 s to 8.62 s (12.0%), raises throughput from 503 to 516 vehicles, and records no measured spillback (0.00 versus 0.15), whereas its mean waiting time is slightly higher (34.82 s versus 32.92 s). We therefore read this demo as evidence of better progression and lower measured spillback in this single run, **not** as evidence of lower per-vehicle delay and **not** as evidence of a causal coordination mechanism; with one evaluation seed and an abbreviated learner it is an existence demonstration only. The phase timelines in `results_pair/phase_timeline.png` show that both controllers converge to alternating greens; the linked variant aligns successive green starts more consistently with the 300 m / 13.89 m/s link travel time. These values come from the released artifact and are reproducible: rebuilding `results_pair/` from scratch and re-running the demo with the same seeds and weights regenerates a byte-identical `coordination.csv` (SHA-256 `33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5`). Because the demo uses one evaluation seed and an abbreviated learner, it is an existence demonstration rather than an independently replicated test.

# VII. DISCUSSION AND LIMITATIONS

The results are consistent with the three proposed mechanisms, but only under specific demand regimes and with unequal evidential strength, and they do not isolate a coordination mechanism. The neighbour slots inform an agent about the phase and queue of the downstream signal, and removing them produces the largest point-estimate ablation penalty under medium demand, although that comparison is not statistically significant at the 0.05 level ($p=0.059$). The spillback penalty makes the agent prefer phases whose outgoing lanes have storage space; it has the smallest exploratory ablation $p$-value under medium demand ($p=0.017$), which is not confirmatory under the declared analysis plan, and in the two-signal demo the linked controller records zero measured spillback. Reward blending aligns green starts (12.0% lower offset error) but does not reduce mean waiting time in that demo, and the $\lambda=0$ ablation is marginally better when all four scenarios are pooled. The mechanism claims should therefore be read as scenario-dependent: the composite design helps most at moderate and surge demand, not uniformly at low or high demand.

**Inferential limitations.** With three evaluation seeds per controller and scenario, the reported tests analyse variability across evaluation runs of essentially one trained policy (two training seeds exist only for the proposed controller and IDQN). This pseudoreplication overstates the effective sample size for comparing controllers. The eight-comparison family was Bonferroni-adjusted, and none of its comparisons remains significant at 0.05; the remaining comparisons are exploratory. Under the outcome-independent 16-comparison family, only high demand versus actuated control reaches adjusted $p=0.0126$, a regime in which the proposed controller is worse than Webster, A4 and IDQN; Table C reports all four high-demand rows. Standardised effect sizes are large but unstable at $n=3$, and the confidence intervals are wide. We therefore describe the medium- and surge-demand results as *point-estimate advantages over actuated control that do not survive multiplicity correction*, and we do not claim statistical superiority over Webster, Max Pressure or IDQN. A training-seed-level re-analysis would require retraining and is listed as pending work below.

**Stakeholder scope.** The objective in Section 3.1 and every reported metric are motor-vehicle measures. Pedestrians, cyclists, transit riders, emergency vehicles and freight users are outside the scope. Phase and offset choices affect them through mechanisms we do not measure: longer or poorly timed pedestrian crossing phases change pedestrian delay and safety; bus priority and transit signal priority are absent from the reward, so transit travel time and reliability are not represented; emergency-vehicle pre-emption is not modelled; and freight is represented only as motor vehicles. Optimising an unstated vehicle-only objective while describing the result as network-wide benefit would be a normative choice; we state it explicitly here rather than imply a multi-modal benefit. We do not claim an equity benefit: the fairness term is a lane-balance regulariser rather than a movement- or group-level equity measure, and no non-vehicle metric was recorded.

**Sensing and communication.** Table A maps observation fields to assumed sources. The neighbour fields may be supplied by short-range messages or by upstream detectors; in the main experiments we assume noiseless, zero-latency delivery at a 5 s cadence. No latency or packet-loss sensitivity study was run, so the value of the neighbour message under impaired communication is unknown. A1 (no neighbour observations) is the local-only fallback and shows the largest medium-demand point-estimate penalty, but that comparison is not significant at the 0.05 level, so the value of the neighbour message is not established as a causal source of the delay gains.

**Emissions and throughput.** Raw CO2 totals scale with throughput, so they are not an emission-efficiency measure. Under medium demand the proposed controller emits 304.93 kg at 986.67 vehicles, or about 0.309 kg/vehicle, versus 297.10 kg at 934.00 vehicles, or about 0.318 kg/vehicle, for Webster. Per-vehicle-kilometre emissions cannot be reported because trip distances are not recorded in the released artifacts, and no significance test was applied to either emissions measure.

**Demand-dependent hybrid policy.** The reported numbers favour different controllers in different regimes (Max Pressure at low demand, the proposed controller at medium and surge, and $\lambda=0$ or IDQN at high demand). A demand-dependent hybrid controller that selects among them would therefore be a plausible alternative path, but it was not evaluated; we do not claim that such a hybrid would improve performance, and we offer it only as a direction for future work.

**Protocol and reproducibility.** The main results come from a 2x2 grid and a scaled training budget; the 3x3 and 1x5 networks were generated and smoke-tested but not used for the headline numbers. Demand was recalibrated because the original values left the network lightly loaded. Webster plans use nominal demand and therefore have an intentional disadvantage under the surge scenario. The implementation uses NumPy rather than PyTorch; the algorithm is implemented as specified, but no cross-implementation validation was run, so numerical equivalence to a PyTorch reference is not verified. Waiting time is computed from completed trips only; generated, arrived and unresolved vehicle counts were not retained in the released artifacts, and throughput differs by up to about 9% across controllers, so a censoring-robust sensitivity check could not be performed and a completion-rate explanation of the medium and surge delay gaps cannot be excluded. The full protocol (five training seeds and ten evaluation seeds) was not run. Table D lists each deviation and its inferential consequence.

## A. Acknowledged limitations and pending work

The following required items could not be resolved within the available data and are explicitly left pending rather than papered over:

* **Surge-aware fixed-time comparator (R5).** No surge-aware Webster run exists. The 18.0% surge advantage over Webster is retained only as a qualified, non-significant comparison against a nominal-demand plan.
* **Two or more training seeds for every ablation (R10).** Ablations use one training seed; their uncertainty is not replicated.
* **Completion/censoring counts and censoring-robust waiting time (R10).** Generated, arrived and unresolved vehicle counts were not recorded; no sensitivity check was run.
* **Training-seed-level re-analysis (R2).** Requires retraining under the full protocol; the present tests use evaluation seeds as units.
* **Integrity U-1 was resolved before this revision**: a fresh, non-resumed execution of the main 2x2 pipeline completed with `ALL DONE` and exit code 0, regenerating `eval.csv`, `means.csv` and `welch_tests.csv` byte-identically to the published artifacts; three targeted component tests (composite penalty and λ-blending, Double-DQN target update, and all 36 Welch comparisons) also passed with exit code 0. The saved logs and comparison manifest are in `paper/pipeline/run_logs/`. Remaining limitations here concern experiments that were never run (listed above), not reproducibility of the reported numbers.
* **Latency/loss sensitivity for the neighbour message (S1) and per-vehicle-kilometre emissions (S2).** Not run / not measurable from the released data.

**AI and limitations disclosure.** AI-assisted research and drafting tools were used to prepare this manuscript and the accompanying study materials; all research decisions, experimental design choices and final claims remain the authors' responsibility. The limitations above are retained in full and are not softened by this revision.

# VIII. CONCLUSION AND FUTURE WORK

We presented a neighbour-aware multi-agent Double DQN for coordinated traffic signal control, framed as a lightweight integration of established components with a particular composite local penalty. Each junction is an autonomous agent with a compact four-neighbour observation, a penalty combining queue, stops, lane balance and spillback, and a shared learner that keeps the **parameter count** independent of network size (per-step inference and rollout computation still scale with the number of junctions). In this SUMO study the controller shows lower waiting-time point estimates than actuated control under medium demand (46.78 s versus 65.72 s; raw $p=0.0079$, adjusted $p=0.063$) and under surge demand (61.57 s versus 94.39 s; raw $p=0.024$, adjusted $p=0.195$), and a 12.0% lower green-wave offset error in a single-seed two-signal demonstration whose mean waiting time is higher. Its medium-demand point estimate also beats IDQN (raw $p=0.025$, adjusted $p=0.196$). No primary comparison in the eight-comparison family survives correction; under an outcome-independent 16-comparison family only high demand versus actuated control does (adjusted $p=0.0126$), a regime in which the proposed controller is not better than Webster, A4 or IDQN. The medium-demand ablation point estimates for neighbour observations, lane balance and spillback are exploratory, with the spillback comparison having the smallest unadjusted $p=0.017$; no causal coordination mechanism is established, reward blending is scenario-dependent, and a censoring explanation of the delay gaps cannot be excluded.

Future work will run the full protocol (3x3 grid, 3600 s episodes, 300 episodes, five training seeds and ten evaluation seeds), retrain ablations with at least two seeds, record completion and censoring counts, add a surge-aware fixed-time comparator, study robustness to communication delays and detector failures, investigate whether the neighbour message can be learned rather than hard-coded, and evaluate a demand-dependent hybrid controller.

# REFERENCES

[1] V. Mnih, K. Kavukcuoglu, D. Silver, et al., "Human-level control through deep reinforcement learning," *Nature*, vol. 518, no. 7540, pp. 529--533, 2015.

[2] M. Wiering, "Multi-agent reinforcement learning for traffic light control," in *Proceedings of the 17th International Conference on Machine Learning (ICML)*, pp. 1151--1158, 2000.

[3] S. El-Tantawy, B. Abdulhai, and H. Abdelgawad, "Multiagent Reinforcement Learning for Integrated Network of Adaptive Traffic Signal Controllers (MARLIN-ATSC): Methodology and Large-Scale Application on Downtown Toronto," *IEEE Transactions on Intelligent Transportation Systems*, vol. 14, no. 3, pp. 1140--1150, 2013.

[4] T. Chu, J. Wang, L. Codecà, and Z. Li, "Multi-Agent Deep Reinforcement Learning for Large-Scale Traffic Signal Control," *IEEE Transactions on Intelligent Transportation Systems*, vol. 21, no. 3, pp. 1086--1095, 2020.

[5] C. Chen, H. Wei, N. Xu, G. Zheng, M. Yang, Y. Xiong, K. Xu, and Z. Li, "Toward a Thousand Lights: Decentralized Deep Reinforcement Learning for Large-Scale Traffic Signal Control," in *Proceedings of the Thirty-Fourth AAAI Conference on Artificial Intelligence (AAAI-20)*, 2020.

[6] H. Van Hasselt, A. Guez, and D. Silver, "Deep Reinforcement Learning with Double Q-learning," in *Proceedings of the Thirtieth AAAI Conference on Artificial Intelligence*, pp. 2094--2100, 2016.

[7] F. V. Webster, "Traffic Signal Settings," Road Research Laboratory, Department of Scientific and Industrial Research, no. Technical Paper No. 39, 1958.

[8] P. Varaiya, "Max pressure control of a network of signalized intersections," *Transportation Research Part C: Emerging Technologies*, vol. 36, pp. 177--195, 2013.

[9] H. Wei, C. Chen, G. Zheng, K. Wu, V. Gayah, K. Xu, and Z. Li, "PressLight: Learning Max Pressure Control to Coordinate Traffic Signals in Arterial Network," in *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '19)*, pp. 1290--1298, 2019.

[10] C. Li, X. Ma, L. Xia, Q. Zhao, and J. Yang, "Fairness Control of Traffic Light via Deep Reinforcement Learning," in *2020 IEEE 16th International Conference on Automation Science and Engineering (CASE)*, pp. 652--658, 2020.

[11] M. Tan, "Multi-Agent Reinforcement Learning: Independent vs. Cooperative Agents," in *Proceedings of the Tenth International Conference on Machine Learning*, pp. 330--337, 1993.

[12] T. Chu, et al., "deeprl\_signal\_control: Multi-agent deep reinforcement learning for large-scale traffic signal control (source code)", https://github.com/cts198859/deeprl\_signal\_control, Accessed 30 November 2026, 2019.

[13] L. Zhang, Q. Wu, J. Shen, L. Lü, B. Du, and J. Wu, "Expression might be enough: representing pressure and demand for reinforcement learning based traffic signal control," in *Proceedings of the 39th International Conference on Machine Learning, PMLR 162*, pp. 26645--26654, 2022.

[14] M. Kolat, B. Kővári, T. Bécsi, and S. Aradi, "Multi-Agent Reinforcement Learning for Traffic Signal Control: A Cooperative Approach," *Sustainability*, vol. 15, no. 4, pp. 3479, 2023.

[15] H. Wei, N. Xu, H. Zhang, G. Zheng, X. Zang, C. Chen, W. Zhang, Y. Zhu, K. Xu, and Z. Li, "CoLight: Learning Network-Level Cooperation for Traffic Signal Control," in *Proceedings of the 28th ACM International Conference on Information and Knowledge Management (CIKM)*, pp. 1913--1922, 2019.

[16] W. Fang, X. Zhao, and C. Zhang, "Fairness-aware multi-agent reinforcement learning and visual perception for adaptive traffic signal control," *Optoelectronics Letters*, vol. 20, pp. 764--768, 2024.

[17] P. Alvarez Lopez, M. Behrisch, L. Bieker-Walz, J. Erdmann, Y. Flötteröd, R. Hilbrich, L. Lücken, J. Rummel, P. Wagner, and E. Wießner, "Microscopic Traffic Simulation using SUMO," in *Proceedings of the 21st International Conference on Intelligent Transportation Systems (ITSC)*, pp. 2575--2582, 2018.
