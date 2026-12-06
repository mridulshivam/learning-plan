# Learning syllabus

Start Sun 06 Dec 2026, end Fri 22 Oct 2027, 276 study days (Mon-Sat; Sundays are review days).


## PYTHON

### NumPy: 06 Dec 2026 to 14 Dec 2026
Resources: NumPy user guide; "From Python to NumPy" (Rougier, free); numpy-100 exercises (GitHub)

- 06 Dec: ndarray internals: dtype, shape, strides, memory layout
- 07 Dec: Indexing: basic, fancy, boolean masks; views vs copies
- 08 Dec: Broadcasting rules and vectorized thinking
- 09 Dec: ufuncs, reductions, axis semantics
- 10 Dec: numpy.linalg: solve, SVD, eig, norms
- 11 Dec: Random Generator API, seeding, sampling distributions
- 12 Dec: einsum, tensordot, advanced reshaping and stacking
- 14 Dec: Performance: loops vs vectorization, memmap; build k-means in pure NumPy

### Pandas and visualization: 15 Dec 2026 to 28 Dec 2026
Resources: Python for Data Analysis 3e (McKinney); Effective Pandas (Matt Harrison); pandas user guide; Matplotlib docs; Fundamentals of Data Visualization (Wilke, free)

- 15 Dec: Series/DataFrame and the Index model
- 16 Dec: Selection: loc, iloc, boolean masks, query
- 17 Dec: Missing data, dtypes, categoricals
- 18 Dec: groupby: split-apply-combine, agg, transform, filter
- 19 Dec: merge, join, concat semantics and pitfalls
- 21 Dec: Reshaping: pivot, melt, stack/unstack, MultiIndex
- 22 Dec: Time series: DatetimeIndex, resample, rolling, shift
- 23 Dec: String ops, apply vs vectorized, method chaining
- 24 Dec: IO: CSV, Parquet, read_sql from PostgreSQL, chunked reads
- 25 Dec: Performance: memory profiling, pyarrow dtypes, Polars intro
- 26 Dec: Matplotlib object-oriented API; Seaborn for diagnostics
- 28 Dec: Build: clean and explore a messy real dataset in one notebook

### Standard library and scripting: 29 Dec 2026 to 11 Jan 2027
Resources: Python docs: Library Reference; Python Module of the Week (PyMOTW); Automate the Boring Stuff (selected chapters)

- 29 Dec: pathlib, os, shutil, tempfile
- 30 Dec: collections: deque, Counter, defaultdict, ChainMap, namedtuple
- 31 Dec: itertools in depth
- 01 Jan: functools: lru_cache, partial, singledispatch, reduce
- 02 Jan: re: regular expressions in depth
- 04 Jan: json, csv, pickle; serialization pitfalls
- 05 Jan: datetime, zoneinfo, time handling
- 06 Jan: logging and argparse; build a real CLI tool
- 07 Jan: subprocess, sys, signal; scheduling scripts (cron)
- 08 Jan: heapq, bisect, array, struct
- 09 Jan: sqlite3 and context managers
- 11 Jan: unittest.mock and pytest fundamentals

### Advanced Python: 12 Jan 2027 to 29 Jan 2027
Resources: Fluent Python 2e (Ramalho); Effective Python (Slatkin); Python Cookbook 3e (Beazley, Jones); Real Python

- 12 Jan: Data model: dunder methods and object protocols
- 13 Jan: Iterators, generators, yield from
- 14 Jan: Closures and decorators (with arguments, class-based)
- 15 Jan: Context managers and contextlib
- 16 Jan: Descriptors, properties, __slots__
- 18 Jan: Metaclasses, __init_subclass__, class decorators
- 19 Jan: Typing: generics, Protocol, TypedDict, mypy
- 20 Jan: dataclasses, enum, pydantic
- 21 Jan: MRO, multiple inheritance, mixins, ABCs
- 22 Jan: Exception design and error-handling patterns
- 23 Jan: Memory model: references, GC, weakref, tracemalloc
- 25 Jan: Concurrency I: GIL, threading, concurrent.futures
- 26 Jan: Concurrency II: multiprocessing, shared memory
- 27 Jan: asyncio: event loop, tasks, gather, async generators
- 28 Jan: Profiling: cProfile, line_profiler, py-spy
- 29 Jan: Native speed: Numba, Cython, ctypes, pybind11 with your C++

### Engineering practices: 30 Jan 2027 to 08 Feb 2027
Resources: Architecture Patterns with Python (cosmicpython.com, free); Python Packaging User Guide; FastAPI docs; Real Python

- 30 Jan: Environments and packaging: venv/uv, pyproject.toml, publishing
- 01 Feb: pytest deep dive: fixtures, parametrization, coverage
- 02 Feb: Code quality: ruff, black, pre-commit, GitHub Actions CI
- 03 Feb: Design patterns in Python: strategy, factory, observer, adapter
- 04 Feb: FastAPI: routing, pydantic, dependency injection
- 05 Feb: FastAPI + PostgreSQL: SQLAlchemy 2.0 and Alembic migrations
- 06 Feb: Docker for Python applications
- 08 Feb: Build: package a small library and publish it to TestPyPI

## POSTGRESQL

### Core SQL, fast track: 06 Dec 2026 to 12 Dec 2026
Resources: pgexercises.com; Practical SQL 2e (DeBarros); PostgreSQL tutorial docs

- 06 Dec: Run current PostgreSQL in Docker; psql mastery, catalogs (\d, information_schema), data types
- 07 Dec: Filtering, NULL logic, CASE, string and date functions
- 08 Dec: Aggregation: GROUP BY, HAVING, FILTER clause
- 09 Dec: Joins: inner, outer, cross, self, semi and anti joins
- 10 Dec: Subqueries, EXISTS, set operations
- 11 Dec: DDL and constraints: PK, FK, CHECK, UNIQUE, EXCLUDE, identity columns
- 12 Dec: INSERT/UPDATE/DELETE, RETURNING, ON CONFLICT upserts, MERGE

### Intermediate and advanced SQL: 14 Dec 2026 to 25 Dec 2026
Resources: The Art of PostgreSQL (Fontaine); Modern SQL (modern-sql.com); PostgreSQL docs: SQL Language

- 14 Dec: CTEs and recursive CTEs (trees and graphs in SQL)
- 15 Dec: Window functions I: ranking and partitions
- 16 Dec: Window functions II: frames, lag/lead, running totals
- 17 Dec: LATERAL joins, generate_series, set-returning functions
- 18 Dec: GROUPING SETS, ROLLUP, CUBE, ordered-set and custom aggregates
- 19 Dec: JSONB: operators, jsonpath, indexing
- 21 Dec: Arrays, ranges, enums, composite and domain types
- 22 Dec: Full-text search: tsvector, ranking, pg_trgm
- 23 Dec: Views, materialized views, generated columns
- 24 Dec: PL/pgSQL functions, procedures, triggers
- 25 Dec: Build: analytics schema with 15 business queries on a real dataset

### Schema design and transactions: 26 Dec 2026 to 04 Jan 2027
Resources: Designing Data-Intensive Applications (Kleppmann) ch. 2-3, 7; PostgreSQL docs: Concurrency Control; Database System Concepts (normalization chapters)

- 26 Dec: Normalization 1NF to BCNF and deliberate denormalization
- 28 Dec: Modeling: ER to schema, many-to-many, soft deletes, temporal data
- 29 Dec: Multi-tenant schemas and audit-log patterns
- 30 Dec: ACID and isolation levels, demonstrated with two live sessions
- 31 Dec: MVCC internals: xmin/xmax, snapshots, tuple visibility
- 01 Jan: Locking: row locks, advisory locks, SKIP LOCKED, deadlocks
- 02 Jan: VACUUM, autovacuum, bloat, HOT updates
- 04 Jan: Partitioning: range, list, hash

### Indexing and performance: 05 Jan 2027 to 13 Jan 2027
Resources: Use The Index, Luke (free); PostgreSQL 14 Internals (Rogov, free PDF); PostgreSQL docs: Performance Tips; pganalyze blog

- 05 Jan: B-tree internals; composite, partial, covering indexes
- 06 Jan: Reading EXPLAIN (ANALYZE, BUFFERS) plans
- 07 Jan: Planner statistics, ANALYZE, cardinality misestimates
- 08 Jan: Join algorithms: nested loop, hash, merge
- 09 Jan: GIN, GiST, BRIN, SP-GiST: when each wins
- 11 Jan: Query rewriting, anti-patterns, pg_stat_statements
- 12 Jan: Config tuning: shared_buffers, work_mem, WAL settings
- 13 Jan: Build: optimize 5 slow queries on a 10M-row table from seconds to milliseconds

### Operations and ML integration: 14 Jan 2027 to 22 Jan 2027
Resources: PostgreSQL docs: Server Administration; pgvector README; Crunchy Data and pganalyze tutorials

- 14 Jan: Roles, privileges, row-level security
- 15 Jan: Backup and restore: pg_dump, pg_basebackup, PITR with WAL archiving
- 16 Jan: Replication (streaming, logical), failover concepts, PgBouncer
- 18 Jan: Postgres from Python: psycopg 3, SQLAlchemy 2.0, COPY bulk loading
- 19 Jan: pgvector: embeddings, HNSW vs IVFFlat, hybrid search
- 20 Jan: Postgres as a feature store; pandas to Postgres at scale
- 21 Jan: Extensions: PostGIS, TimescaleDB, pg_cron
- 22 Jan: Capstone: semantic search service on Postgres + pgvector

### Analytics engineering: 23 Jan 2027 to 29 Jan 2027
Resources: Designing Data-Intensive Applications ch. 3, 10; The Data Warehouse Toolkit (Kimball); DuckDB and dbt docs

- 23 Jan: OLTP vs OLAP, columnar storage, star and snowflake schemas
- 25 Jan: DuckDB and Parquet for local analytics
- 26 Jan: dbt: models, tests, lineage
- 27 Jan: ELT pipeline orchestrated with Airflow or Prefect
- 28 Jan: Slowly changing dimensions and incremental loads
- 29 Jan: Build: end-to-end warehouse for one dataset with a dashboard

## AI / ML

### Phase 1: Math for ML: 06 Dec 2026 to 30 Jan 2027
Resources: Mathematics for Machine Learning (Deisenroth, free PDF); MIT 18.06 (Strang); 3Blue1Brown Essence of Linear Algebra and Calculus; Harvard Stat 110 (Blitzstein)

- 06 Dec: Vectors, norms, inner products, geometry of linear maps (2 days)
- 08 Dec: Matrix multiplication, rank, column space, null space (2 days)
- 10 Dec: Linear systems and LU/QR decompositions (2 days)
- 12 Dec: Eigenvalues, eigenvectors, diagonalization (2 days)
- 15 Dec: SVD and low-rank approximation (2 days)
- 17 Dec: Projections and least squares as geometry (2 days)
- 19 Dec: PCA derived from first principles (2 days)
- 22 Dec: Gradients, directional derivatives, multivariable calculus (2 days)
- 24 Dec: Chain rule, Jacobians, Hessians (2 days)
- 26 Dec: Matrix calculus: gradients of common ML losses (2 days)
- 29 Dec: Probability: axioms, conditioning, Bayes (2 days)
- 31 Dec: Random variables, expectation, variance, covariance (2 days)
- 02 Jan: Key distributions: Bernoulli, Binomial, Gaussian, Poisson, Beta, Dirichlet (2 days)
- 05 Jan: Multivariate Gaussian (2 days)
- 07 Jan: LLN, CLT, concentration inequalities (2 days)
- 09 Jan: MLE and MAP, and how they produce loss functions (2 days)
- 12 Jan: Information theory: entropy, KL divergence, cross-entropy, mutual information (2 days)
- 14 Jan: Estimators, bias-variance, confidence intervals (2 days)
- 16 Jan: Hypothesis testing, multiple comparisons, A/B test basics (2 days)
- 19 Jan: Bayesian inference and conjugate priors (2 days)
- 21 Jan: Convex optimization, gradient descent convergence (2 days)
- 23 Jan: Lagrange multipliers, KKT, duality (2 days)
- 26 Jan: SGD, momentum, Adam: implement each (2 days)
- 28 Jan: Markov chains and MCMC (Metropolis-Hastings) (2 days)
- 30 Jan: Linear regression three ways: normal equation, GD, SGD

### Phase 2: Classical machine learning: 01 Feb 2027 to 21 Apr 2027
Resources: ISLP (An Introduction to Statistical Learning with Python, free); Hands-On ML 3e (Géron); Stanford CS229 notes; Probabilistic Machine Learning: An Introduction (Murphy, free); scikit-learn user guide

- 01 Feb: ML workflow: splits, leakage, sklearn pipelines (2 days)
- 03 Feb: Linear regression in depth: assumptions, diagnostics, statsmodels (2 days)
- 05 Feb: Regularization: ridge, lasso, elastic net (2 days)
- 08 Feb: Logistic regression and softmax from scratch (2 days)
- 10 Feb: Evaluation: precision/recall, ROC-AUC, PR curves, log loss, calibration (2 days)
- 12 Feb: Cross-validation: stratified, grouped, time-series splits (2 days)
- 15 Feb: Feature engineering: encodings, scaling, interactions, target encoding (2 days)
- 17 Feb: Missing and imbalanced data: class weights, SMOTE, thresholding (2 days)
- 19 Feb: k-NN, distance metrics, curse of dimensionality (2 days)
- 22 Feb: Naive Bayes, LDA, QDA: generative vs discriminative (2 days)
- 24 Feb: SVM I: max margin and hinge loss (2 days)
- 26 Feb: SVM II: kernels and the dual form (2 days)
- 01 Mar: Decision trees from scratch: Gini, entropy, pruning (2 days)
- 03 Mar: Bagging and random forests, OOB error (2 days)
- 05 Mar: Gradient boosting derived as functional gradient descent (2 days)
- 08 Mar: XGBoost, LightGBM, CatBoost: internals and tuning (2 days)
- 10 Mar: Hyperparameter search: random, Bayesian (Optuna) (2 days)
- 12 Mar: Interpretation: permutation importance, PDP, SHAP, LIME (2 days)
- 15 Mar: Clustering: k-means, k-means++, evaluation (2 days)
- 17 Mar: Gaussian mixtures and the EM algorithm (2 days)
- 19 Mar: Hierarchical, DBSCAN, spectral clustering (2 days)
- 22 Mar: t-SNE, UMAP, manifold learning (2 days)
- 24 Mar: Anomaly detection: isolation forest, one-class SVM (2 days)
- 26 Mar: Time series: stationarity, ARIMA, exponential smoothing (2 days)
- 29 Mar: Time series with ML: lag features, walk-forward validation (2 days)
- 31 Mar: Recommender systems: collaborative filtering, matrix factorization (2 days)
- 02 Apr: Learning to rank: LambdaMART (2 days)
- 05 Apr: Probabilistic graphical models: Bayesian networks, HMMs (2 days)
- 07 Apr: Gaussian processes and Bayesian optimization (2 days)
- 09 Apr: Causal inference: confounding, propensity scores, uplift (2 days)
- 12 Apr: Experiment design: power, sequential testing (2 days)
- 14 Apr: Statistical learning theory: VC dimension, generalization bounds (2 days)
- 16 Apr: Ensembling: stacking, blending, Kaggle tabular tricks (2 days)
- 19 Apr: Project 1/3: Kaggle tabular competition, EDA and baseline
- 20 Apr: Project 2/3: feature engineering and model zoo
- 21 Apr: Project 3/3: ensembling, error analysis, GitHub write-up

### Phase 3: Deep learning: 22 Apr 2027 to 23 Jun 2027
Resources: Karpathy Neural Networks: Zero to Hero; d2l.ai; Understanding Deep Learning (Prince, free); Stanford CS231n; PyTorch tutorials; Deep Learning (Goodfellow et al.), selected chapters

- 22 Apr: Perceptron, MLP, universal approximation, forward pass in NumPy (2 days)
- 24 Apr: Backpropagation: derive it and build a micrograd-style autograd engine (2 days)
- 27 Apr: Loss functions, activations, initialization (Xavier, He) (2 days)
- 29 Apr: PyTorch fundamentals: tensors, autograd, devices (2 days)
- 01 May: nn.Module, Dataset/DataLoader, training loop, checkpointing (2 days)
- 04 May: Optimizers: SGD, momentum, RMSprop, Adam, AdamW; schedules and warmup (2 days)
- 06 May: Regularization: dropout, weight decay, early stopping, label smoothing (2 days)
- 08 May: Normalization: BatchNorm, LayerNorm, GroupNorm (2 days)
- 11 May: Debugging training: Karpathy's recipe, overfit one batch, gradient checks (2 days)
- 13 May: Experiment tracking with Weights & Biases; reproducibility
- 14 May: Convolutions: arithmetic, receptive fields, conv from scratch (2 days)
- 17 May: CNN architectures: LeNet, VGG, ResNet and skip connections (2 days)
- 19 May: Modern CNNs and transfer learning: EfficientNet, ConvNeXt (2 days)
- 21 May: Project 1/2: custom image classifier, data pipeline and baseline
- 22 May: Project 2/2: fine-tuning, error analysis, Gradio demo
- 24 May: RNNs, vanishing gradients, LSTM, GRU (2 days)
- 26 May: Seq2seq and attention (2 days)
- 28 May: Self-attention, multi-head attention, positional encodings (2 days)
- 31 May: The transformer block built from scratch in PyTorch (2 days)
- 02 Jun: Project 1/3: character-level GPT in the style of nanoGPT, data and model
- 03 Jun: Project 2/3: training loop and sampling
- 04 Jun: Project 3/3: scale up, ablations, write-up
- 05 Jun: Embeddings: word2vec, GloVe, learned embeddings (2 days)
- 08 Jun: Autoencoders and VAEs (derive the ELBO) (2 days)
- 10 Jun: GANs: training dynamics, WGAN (2 days)
- 12 Jun: Diffusion models: DDPM derivation and implementation (2 days)
- 15 Jun: Mixed precision, gradient accumulation, torch.compile (2 days)
- 17 Jun: Distributed training: DDP, FSDP, DeepSpeed concepts, GPU memory math (2 days)
- 19 Jun: Graph neural networks: message passing, GCN, GAT (2 days)
- 22 Jun: Self-supervised and contrastive learning: SimCLR, MoCo (2 days)

### Phase 4: NLP and LLMs: 24 Jun 2027 to 19 Aug 2027
Resources: Stanford CS224N; Stanford CS336 (LLMs from scratch); Build a Large Language Model From Scratch (Raschka); Hugging Face LLM course; Speech and Language Processing (Jurafsky, Martin); NLP with Transformers (Tunstall et al.)

- 24 Jun: Tokenization: BPE, WordPiece, SentencePiece (write a BPE tokenizer) (2 days)
- 26 Jun: Classical NLP: TF-IDF, BM25, n-gram LMs, perplexity (2 days)
- 29 Jun: BERT, GPT, T5: encoders, decoders, encoder-decoders (2 days)
- 01 Jul: Hugging Face ecosystem: transformers, datasets, tokenizers, Trainer (2 days)
- 03 Jul: Fine-tuning for classification, NER, QA (2 days)
- 06 Jul: Scaling laws, compute-optimal training, data curation (2 days)
- 08 Jul: Pretraining pipeline: cleaning, dedup, packing, training a small LM (2 days)
- 10 Jul: Modern LLM architecture: RoPE, GQA, RMSNorm, SwiGLU, MoE (2 days)
- 13 Jul: Decoding: greedy, beam, top-k/top-p, temperature, constrained decoding (2 days)
- 15 Jul: Inference optimization: KV cache, quantization, vLLM, speculative decoding (2 days)
- 17 Jul: Supervised fine-tuning and chat templates (2 days)
- 20 Jul: LoRA and QLoRA: fine-tune a 7B model on one GPU (2 days)
- 22 Jul: Preference optimization: RLHF, PPO, DPO, GRPO (2 days)
- 24 Jul: LLM evaluation: benchmarks, LLM-as-judge, contamination (2 days)
- 27 Jul: Prompting, structured outputs, function calling (2 days)
- 29 Jul: RAG I: chunking, embeddings, vector search with pgvector (2 days)
- 31 Jul: RAG II: hybrid search, reranking, query rewriting (2 days)
- 03 Aug: RAG III: evaluation (Ragas), failure analysis, GraphRAG overview (2 days)
- 05 Aug: Agents: ReAct, tool use, planning, memory (build one from scratch) (2 days)
- 07 Aug: Multi-agent systems, MCP, orchestration, guardrails (2 days)
- 10 Aug: Project 1/3: production RAG app, ingestion and retrieval on Postgres
- 11 Aug: Project 2/3: generation, evaluation harness
- 12 Aug: Project 3/3: FastAPI, Docker, eval report
- 13 Aug: Multimodal models: CLIP, vision-language models (2 days)
- 16 Aug: Speech: Whisper, ASR and TTS basics
- 17 Aug: LLM security: prompt injection, jailbreaks, data leakage
- 18 Aug: Project 1/2: domain fine-tune of a small LLM, data and training
- 19 Aug: Project 2/2: evaluation and write-up

### Phase 5: Vision, RL and specialization: 20 Aug 2027 to 13 Sep 2027
Resources: Stanford CS231n; Computer Vision: Algorithms and Applications (Szeliski, free); Sutton and Barto (free); OpenAI Spinning Up; Hugging Face Deep RL course

- 20 Aug: Classical CV with OpenCV: filters, features, geometry (2 days)
- 23 Aug: Object detection: R-CNN family, YOLO, mAP (2 days)
- 25 Aug: Segmentation: U-Net, Mask R-CNN, SAM (2 days)
- 27 Aug: Vision transformers: ViT, Swin, DINOv2 (2 days)
- 30 Aug: RL foundations: MDPs, Bellman equations, dynamic programming (2 days)
- 01 Sep: Monte Carlo and TD learning, Q-learning (2 days)
- 03 Sep: Deep Q-Networks (2 days)
- 06 Sep: Policy gradients: REINFORCE, actor-critic, PPO from scratch (2 days)
- 08 Sep: Project: train an RL agent on a Gymnasium environment
- 09 Sep: Uncertainty in deep learning: MC dropout, ensembles, conformal prediction (2 days)
- 11 Sep: Responsible AI: fairness metrics, bias audits, model cards
- 13 Sep: Pick your specialization and plan an 8-week deep dive

### Phase 6: MLOps, systems and capstone: 14 Sep 2027 to 22 Oct 2027
Resources: Designing Machine Learning Systems (Chip Huyen); Made With ML; Full Stack Deep Learning; MLOps Zoomcamp (DataTalks.Club); Google Rules of Machine Learning

- 14 Sep: ML system design: requirements, data, features, serving, monitoring (2 days)
- 16 Sep: Data pipelines, orchestration, data validation (Pandera, Great Expectations) (2 days)
- 18 Sep: Experiment and model management: MLflow, DVC, model registry (2 days)
- 21 Sep: Model serving: FastAPI, batching, ONNX, Triton (2 days)
- 23 Sep: Containers and Kubernetes basics for ML (2 days)
- 25 Sep: CI/CD for ML: tests for data and models (2 days)
- 28 Sep: Cloud ML: SageMaker or Vertex AI, cost control (2 days)
- 30 Sep: Monitoring: data drift, concept drift, alerting (Evidently) (2 days)
- 02 Oct: Feature stores and online/offline consistency (2 days)
- 05 Oct: GPU programming mental model: CUDA basics, Triton kernels, profiling (2 days)
- 07 Oct: Scaling data: Spark, Polars, DuckDB, Ray (2 days)
- 09 Oct: Open source contribution: from reading the issue tracker to your first PR
- 11 Oct: Capstone 1: problem, metrics, system diagram
- 12 Oct: Capstone 2: data collection and baseline
- 13 Oct: Capstone 3: modeling iteration
- 14 Oct: Capstone 4: modeling iteration and evaluation
- 15 Oct: Capstone 5: serving API
- 16 Oct: Capstone 6: monitoring and CI/CD
- 18 Oct: Capstone 7: technical blog post and README
- 19 Oct: Interview prep: ML fundamentals and derivations
- 20 Oct: Interview prep: deep learning and LLM questions
- 21 Oct: Interview prep: ML system design mock
- 22 Oct: Portfolio: polish GitHub, resume, LinkedIn

## DSA (C++ AND PYTHON)

### Foundations (arrays to binary search): 06 Dec 2026 to 16 Dec 2026
Resources: NeetCode roadmap (neetcode.io); cp-algorithms.com; CLRS as reference; C++ STL and Python collections docs

- 06 Dec: Hash maps and sets (unordered_map vs dict) | 1 Two Sum; 49 Group Anagrams; 128 Longest Consecutive Sequence
- 07 Dec: Prefix sums and array tricks | 238 Product of Array Except Self; 560 Subarray Sum Equals K; 525 Contiguous Array
- 08 Dec: Two pointers | 15 3Sum; 11 Container With Most Water; 42 Trapping Rain Water
- 09 Dec: Sliding window | 3 Longest Substring Without Repeating Characters; 424 Longest Repeating Character Replacement; 76 Minimum Window Substring
- 10 Dec: Stacks and monotonic stacks | 739 Daily Temperatures; 84 Largest Rectangle in Histogram; 853 Car Fleet
- 11 Dec: Queues and monotonic deque | 232 Implement Queue using Stacks; 155 Min Stack; 239 Sliding Window Maximum
- 12 Dec: Binary search on indices | 33 Search in Rotated Sorted Array; 153 Find Minimum in Rotated Sorted Array; 981 Time Based Key-Value Store
- 14 Dec: Binary search on the answer | 875 Koko Eating Bananas; 1011 Capacity To Ship Packages Within D Days; 4 Median of Two Sorted Arrays
- 15 Dec: Sorting, comparators, partitioning | 912 Sort an Array; 75 Sort Colors; 179 Largest Number
- 16 Dec: Recursion and divide and conquer | 50 Pow(x, n); 169 Majority Element; 240 Search a 2D Matrix II

### Linked lists: 17 Dec 2026 to 19 Dec 2026
Resources: NeetCode roadmap; CLRS ch. 10

- 17 Dec: Reversal and pointer manipulation | 206 Reverse Linked List; 21 Merge Two Sorted Lists; 141 Linked List Cycle
- 18 Dec: Fast/slow pointers and rearrangement | 143 Reorder List; 19 Remove Nth Node From End of List; 142 Linked List Cycle II
- 19 Dec: Design with linked lists | 138 Copy List with Random Pointer; 146 LRU Cache; 25 Reverse Nodes in k-Group

### Trees (new topic: go deep, implement everything in both languages): 21 Dec 2026 to 31 Dec 2026
Resources: NeetCode roadmap; CLRS ch. 12-13; Striver's tree playlist; cp-algorithms.com

- 21 Dec: Binary tree structure and DFS traversals, recursive and iterative | 94 Binary Tree Inorder Traversal; 104 Maximum Depth of Binary Tree; 226 Invert Binary Tree
- 22 Dec: BFS and level-order variants | 102 Binary Tree Level Order Traversal; 199 Binary Tree Right Side View; 103 Binary Tree Zigzag Level Order Traversal
- 23 Dec: Tree recursion: return values vs globals | 543 Diameter of Binary Tree; 110 Balanced Binary Tree; 124 Binary Tree Maximum Path Sum
- 24 Dec: Comparing trees and subtrees | 100 Same Tree; 572 Subtree of Another Tree; 101 Symmetric Tree
- 25 Dec: BST properties and operations | 98 Validate Binary Search Tree; 700 Search in a Binary Search Tree; 450 Delete Node in a BST
- 26 Dec: Inorder tricks and BST iterators | 230 Kth Smallest Element in a BST; 173 Binary Search Tree Iterator; 235 Lowest Common Ancestor of a BST
- 28 Dec: LCA, paths, root-to-leaf problems | 236 Lowest Common Ancestor of a Binary Tree; 112 Path Sum; 437 Path Sum III
- 29 Dec: Constructing trees | 105 Construct Binary Tree from Preorder and Inorder Traversal; 106 Construct Binary Tree from Inorder and Postorder Traversal; 108 Convert Sorted Array to Binary Search Tree
- 30 Dec: Serialization, flattening, Morris traversal | 297 Serialize and Deserialize Binary Tree; 114 Flatten Binary Tree to Linked List; 1448 Count Good Nodes in Binary Tree
- 31 Dec: Self-balancing trees: AVL rotations (implement AVL in C++) | 1382 Balance a Binary Search Tree; 1305 All Elements in Two Binary Search Trees; 897 Increasing Order Search Tree

### Tries and heaps: 01 Jan 2027 to 05 Jan 2027
Resources: NeetCode roadmap; CLRS ch. 6

- 01 Jan: Trie | 208 Implement Trie; 211 Design Add and Search Words Data Structure; 212 Word Search II
- 02 Jan: Heaps and priority queues (heapq vs priority_queue) | 703 Kth Largest Element in a Stream; 1046 Last Stone Weight; 973 K Closest Points to Origin
- 04 Jan: Top-K and two-heap patterns | 295 Find Median from Data Stream; 621 Task Scheduler; 355 Design Twitter
- 05 Jan: Merging and scheduling with heaps | 23 Merge k Sorted Lists; 767 Reorganize String; 502 IPO

### Backtracking: 06 Jan 2027 to 09 Jan 2027
Resources: NeetCode roadmap; Striver recursion/backtracking sheet

- 06 Jan: Subsets and combinations | 78 Subsets; 90 Subsets II; 39 Combination Sum
- 07 Jan: Permutations and pruning | 46 Permutations; 47 Permutations II; 40 Combination Sum II
- 08 Jan: Grid, word and partition search | 79 Word Search; 131 Palindrome Partitioning; 17 Letter Combinations of a Phone Number
- 09 Jan: Constraint satisfaction | 51 N-Queens; 37 Sudoku Solver; 93 Restore IP Addresses

### Graphs (new topic: go deep, implement everything in both languages): 11 Jan 2027 to 26 Jan 2027
Resources: NeetCode graph section; CLRS ch. 20-24; cp-algorithms.com; Striver graph series

- 11 Jan: Representations, BFS and DFS in C++ and Python | 133 Clone Graph; 797 All Paths From Source to Target; 547 Number of Provinces
- 12 Jan: Grid graphs: flood fill and islands | 200 Number of Islands; 695 Max Area of Island; 463 Island Perimeter
- 13 Jan: Multi-source BFS | 994 Rotting Oranges; 1091 Shortest Path in Binary Matrix; 542 01 Matrix
- 14 Jan: Boundary and reverse flood fill | 417 Pacific Atlantic Water Flow; 130 Surrounded Regions; 1020 Number of Enclaves
- 15 Jan: Cycle detection, directed and undirected | 207 Course Schedule; 802 Find Eventual Safe States
- 16 Jan: Topological sort: Kahn and DFS | 210 Course Schedule II; 953 Verifying an Alien Dictionary; 310 Minimum Height Trees
- 18 Jan: Bipartite graphs and coloring | 785 Is Graph Bipartite?; 886 Possible Bipartition
- 19 Jan: Union-Find with rank and path compression | 684 Redundant Connection; 721 Accounts Merge; 990 Satisfiability of Equality Equations
- 20 Jan: Unweighted shortest paths and word graphs | 127 Word Ladder; 752 Open the Lock; 433 Minimum Genetic Mutation
- 21 Jan: Dijkstra | 743 Network Delay Time; 1631 Path With Minimum Effort; 778 Swim in Rising Water
- 22 Jan: Bellman-Ford and BFS with state | 787 Cheapest Flights Within K Stops; 1129 Shortest Path with Alternating Colors
- 23 Jan: Minimum spanning trees: Kruskal and Prim | 1584 Min Cost to Connect All Points; 1489 Find Critical and Pseudo-Critical Edges in MST
- 25 Jan: Floyd-Warshall and weighted relations | 1334 Find the City With the Smallest Number of Neighbors; 399 Evaluate Division
- 26 Jan: Eulerian paths, bridges, SCC (Tarjan, Kosaraju) | 332 Reconstruct Itinerary; 1192 Critical Connections in a Network

### Dynamic programming: 27 Jan 2027 to 12 Feb 2027
Resources: NeetCode DP section; Errichto and Striver DP series; CLRS ch. 14; Atcoder DP contest (practice set)

- 27 Jan: From recursion to memoization to tabulation | 70 Climbing Stairs; 509 Fibonacci Number; 746 Min Cost Climbing Stairs
- 28 Jan: 1D DP I | 198 House Robber; 213 House Robber II; 91 Decode Ways
- 29 Jan: 1D DP II | 322 Coin Change; 139 Word Break; 152 Maximum Product Subarray
- 30 Jan: LIS and its patterns | 300 Longest Increasing Subsequence; 673 Number of Longest Increasing Subsequence; 354 Russian Doll Envelopes
- 01 Feb: Palindromic DP | 5 Longest Palindromic Substring; 647 Palindromic Substrings; 516 Longest Palindromic Subsequence
- 02 Feb: 0/1 knapsack | 416 Partition Equal Subset Sum; 494 Target Sum; 474 Ones and Zeroes
- 03 Feb: Unbounded knapsack | 518 Coin Change II; 377 Combination Sum IV; 279 Perfect Squares
- 04 Feb: Grid DP | 62 Unique Paths; 64 Minimum Path Sum; 221 Maximal Square
- 05 Feb: 2D string DP | 1143 Longest Common Subsequence; 72 Edit Distance; 115 Distinct Subsequences
- 06 Feb: Hard string DP | 97 Interleaving String; 10 Regular Expression Matching; 44 Wildcard Matching
- 08 Feb: State-machine DP (stocks) | 121 Best Time to Buy and Sell Stock; 309 Best Time to Buy and Sell Stock with Cooldown; 188 Best Time to Buy and Sell Stock IV
- 09 Feb: Interval DP | 312 Burst Balloons; 1547 Minimum Cost to Cut a Stick; 96 Unique Binary Search Trees
- 10 Feb: DP on trees | 337 House Robber III; 968 Binary Tree Cameras; 834 Sum of Distances in Tree
- 11 Feb: Bitmask DP | 698 Partition to K Equal Sum Subsets; 847 Shortest Path Visiting All Nodes; 1125 Smallest Sufficient Team
- 12 Feb: DP optimization and digit DP | 233 Number of Digit One; 1235 Maximum Profit in Job Scheduling; 329 Longest Increasing Path in a Matrix

### Greedy, intervals, math, bits: 13 Feb 2027 to 19 Feb 2027
Resources: NeetCode roadmap; cp-algorithms.com

- 13 Feb: Greedy I | 53 Maximum Subarray; 55 Jump Game; 45 Jump Game II
- 15 Feb: Greedy II | 134 Gas Station; 763 Partition Labels; 135 Candy
- 16 Feb: Intervals | 56 Merge Intervals; 57 Insert Interval; 435 Non-overlapping Intervals
- 17 Feb: Number theory: gcd, sieve, modular arithmetic | 204 Count Primes; 43 Multiply Strings; 202 Happy Number
- 18 Feb: Bit manipulation | 136 Single Number; 191 Number of 1 Bits; 338 Counting Bits
- 19 Feb: Matrix and simulation | 48 Rotate Image; 54 Spiral Matrix; 73 Set Matrix Zeroes

### Advanced structures and design: 20 Feb 2027 to 25 Feb 2027
Resources: cp-algorithms.com; CLRS ch. 14-15; Competitive Programmer's Handbook (Laaksonen, free)

- 20 Feb: Segment tree: point update, range query | 307 Range Sum Query - Mutable; 315 Count of Smaller Numbers After Self; 699 Falling Squares
- 22 Feb: Fenwick tree (BIT) | 493 Reverse Pairs; 1649 Create Sorted Array through Instructions; 327 Count of Range Sum
- 23 Feb: String algorithms: KMP, Z-function, rolling hash | 28 Find the Index of the First Occurrence in a String; 214 Shortest Palindrome; 187 Repeated DNA Sequences
- 24 Feb: Binary lifting and LCA queries | 1483 Kth Ancestor of a Tree Node
- 25 Feb: Design problems | 460 LFU Cache; 380 Insert Delete GetRandom O(1); 432 All O`one Data Structure
