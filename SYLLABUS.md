# Learning syllabus

Start Sun 06 Dec 2026, end Sat 06 Nov 2027, 289 study days (Mon-Sat; Sundays are review days).


## PYTHON

### Setup and Python refresher: 06 Dec 2026 to 10 Dec 2026
Watch from 06 Dec: [CS50P: Introduction to Programming with Python (Harvard, David Malan)](https://www.youtube.com/results?search_query=CS50P+Harvard+Introduction+to+Programming+with+Python&sp=EgIQAw%3D%3D)
Extra reading (optional): Python official tutorial; Python Crash Course (Matthes), selected chapters; VS Code Python docs; Real Python

- 06 Dec: Set up your workspace: Python 3.12, VS Code, venv, pip, Jupyter
- 07 Dec: Lists, tuples, dicts and sets: operations and when to use each
- 08 Dec: Functions: arguments, defaults, return values, lambda, scope
- 09 Dec: Comprehensions and loops the Python way
- 10 Dec: Files, exceptions and modules

### NumPy: 11 Dec 2026 to 26 Dec 2026
Watch from 11 Dec: [Complete Python NumPy Tutorial (Keith Galli, freeCodeCamp)](https://www.youtube.com/results?search_query=Keith+Galli+Complete+Python+NumPy+Tutorial+freeCodeCamp&sp=EgIQAw%3D%3D)
Extra reading (optional): NumPy user guide (Absolute Beginners section first); "From Python to NumPy" (Rougier, free); numpy-100 exercises (GitHub)

- 11 Dec: Why NumPy: lists vs arrays, creating arrays
- 12 Dec: Shape and reshape: 1D, 2D, 3D arrays
- 14 Dec: Indexing and slicing
- 15 Dec: Math on arrays: element-wise operations and totals
- 16 Dec: Boolean masks and filtering
- 17 Dec: Matplotlib quick start: line, scatter, histogram
- 18 Dec: Broadcasting rules and vectorized thinking
- 19 Dec: Fancy indexing; views vs copies
- 21 Dec: ufuncs, reductions and axis semantics in depth
- 22 Dec: numpy.linalg: solve, SVD, eig, norms
- 23 Dec: Random Generator API, seeding, sampling distributions
- 24 Dec: ndarray internals: dtype, shape, strides, memory layout
- 25 Dec: einsum, tensordot, advanced reshaping and stacking
- 26 Dec: Performance: loops vs vectorization, memmap; build k-means in pure NumPy

### Pandas and visualization: 28 Dec 2026 to 11 Jan 2027
Watch from 28 Dec: [Python Pandas Tutorial series (Corey Schafer)](https://www.youtube.com/results?search_query=Corey+Schafer+Python+Pandas+Tutorial&sp=EgIQAw%3D%3D)
Extra reading (optional): Python for Data Analysis 3e (McKinney); Effective Pandas (Matt Harrison); pandas user guide; Matplotlib docs; Fundamentals of Data Visualization (Wilke, free)

- 28 Dec: First steps with pandas: read a CSV, head, info, describe, select columns, simple filters
- 29 Dec: Series/DataFrame and the Index model
- 30 Dec: Selection: loc, iloc, boolean masks, query
- 31 Dec: Missing data, dtypes, categoricals
- 01 Jan: groupby: split-apply-combine, agg, transform, filter
- 02 Jan: merge, join, concat semantics and pitfalls
- 04 Jan: Reshaping: pivot, melt, stack/unstack, MultiIndex
- 05 Jan: Time series: DatetimeIndex, resample, rolling, shift
- 06 Jan: String ops, apply vs vectorized, method chaining
- 07 Jan: IO: CSV, Parquet, read_sql from PostgreSQL, chunked reads
- 08 Jan: Performance: memory profiling, pyarrow dtypes, Polars intro
- 09 Jan: Matplotlib object-oriented API; Seaborn for diagnostics
- 11 Jan: Build: clean and explore a messy real dataset in one notebook

### Standard library and scripting: 12 Jan 2027 to 25 Jan 2027
Watch from 12 Jan: [Python Tutorials (Corey Schafer)](https://www.youtube.com/results?search_query=Corey+Schafer+Python+Tutorial+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): Python docs: Library Reference; Python Module of the Week (PyMOTW); Automate the Boring Stuff (selected chapters)

- 12 Jan: pathlib, os, shutil, tempfile
- 13 Jan: collections: deque, Counter, defaultdict, ChainMap, namedtuple
- 14 Jan: itertools in depth
- 15 Jan: functools: lru_cache, partial, singledispatch, reduce
- 16 Jan: re: regular expressions in depth
- 18 Jan: json, csv, pickle; serialization pitfalls
- 19 Jan: datetime, zoneinfo, time handling
- 20 Jan: logging and argparse; build a real CLI tool
- 21 Jan: subprocess, sys, signal; scheduling scripts (cron)
- 22 Jan: heapq, bisect, array, struct
- 23 Jan: sqlite3 and context managers
- 25 Jan: unittest.mock and pytest fundamentals

### Advanced Python: 26 Jan 2027 to 12 Feb 2027
Watch from 26 Jan: [Intermediate Python Programming Course (Patrick Loeber, freeCodeCamp)](https://www.youtube.com/results?search_query=Patrick+Loeber+Intermediate+Python+Programming+Course+freeCodeCamp&sp=EgIQAw%3D%3D)
Extra reading (optional): Fluent Python 2e (Ramalho); Effective Python (Slatkin); Python Cookbook 3e (Beazley, Jones); Real Python

- 26 Jan: Data model: dunder methods and object protocols
- 27 Jan: Iterators, generators, yield from
- 28 Jan: Closures and decorators (with arguments, class-based)
- 29 Jan: Context managers and contextlib
- 30 Jan: Descriptors, properties, __slots__
- 01 Feb: Metaclasses, __init_subclass__, class decorators
- 02 Feb: Typing: generics, Protocol, TypedDict, mypy
- 03 Feb: dataclasses, enum, pydantic
- 04 Feb: MRO, multiple inheritance, mixins, ABCs
- 05 Feb: Exception design and error-handling patterns
- 06 Feb: Memory model: references, GC, weakref, tracemalloc
- 08 Feb: Concurrency I: GIL, threading, concurrent.futures
- 09 Feb: Concurrency II: multiprocessing, shared memory
- 10 Feb: asyncio: event loop, tasks, gather, async generators
- 11 Feb: Profiling: cProfile, line_profiler, py-spy
- 12 Feb: Native speed: Numba, Cython, ctypes, pybind11 with your C++

### Engineering practices: 13 Feb 2027 to 22 Feb 2027
Watch from 13 Feb: [Python API Development, Comprehensive Course (Sanjeev Thiyagarajan, freeCodeCamp)](https://www.youtube.com/results?search_query=Sanjeev+Thiyagarajan+Python+API+Development+Comprehensive+Course+freeCodeCamp&sp=EgIQAw%3D%3D)
Extra reading (optional): Architecture Patterns with Python (cosmicpython.com, free); Python Packaging User Guide; FastAPI docs; Real Python

- 13 Feb: Environments and packaging: venv/uv, pyproject.toml, publishing
- 15 Feb: pytest deep dive: fixtures, parametrization, coverage
- 16 Feb: Code quality: ruff, black, pre-commit, GitHub Actions CI
- 17 Feb: Design patterns in Python: strategy, factory, observer, adapter
- 18 Feb: FastAPI: routing, pydantic, dependency injection
- 19 Feb: FastAPI + PostgreSQL: SQLAlchemy 2.0 and Alembic migrations
- 20 Feb: Docker for Python applications
- 22 Feb: Build: package a small library and publish it to TestPyPI

## POSTGRESQL

### Core SQL, fast track: 06 Dec 2026 to 18 Dec 2026
Watch from 06 Dec: [Learn PostgreSQL Tutorial: Full Course for Beginners (freeCodeCamp)](https://www.youtube.com/results?search_query=Learn+PostgreSQL+Tutorial+Full+Course+for+Beginners+freeCodeCamp&sp=EgIQAw%3D%3D)
Extra reading (optional): pgexercises.com; SQLBolt (interactive lessons); Practical SQL 2e (DeBarros); PostgreSQL tutorial docs

- 06 Dec: What a database is: tables, rows, columns, keys; install PostgreSQL and make your first table
- 07 Dec: SELECT basics: columns, aliases, DISTINCT, ORDER BY, LIMIT
- 08 Dec: WHERE filtering: comparisons, AND/OR/NOT, IN, BETWEEN, LIKE
- 09 Dec: Data types and NULL: numbers, text, dates, booleans
- 10 Dec: Built-in functions and CASE
- 11 Dec: Aggregation: GROUP BY, HAVING, FILTER clause
- 12 Dec: Joins I: keys and INNER JOIN
- 14 Dec: Joins II: LEFT, RIGHT, FULL, self and anti joins
- 15 Dec: Subqueries, EXISTS, set operations
- 16 Dec: DDL and constraints: PK, FK, CHECK, UNIQUE, EXCLUDE, identity columns
- 17 Dec: INSERT/UPDATE/DELETE, RETURNING, ON CONFLICT upserts, MERGE
- 18 Dec: psql mastery and PostgreSQL in Docker; catalogs (\d, information_schema)

### Intermediate and advanced SQL: 19 Dec 2026 to 31 Dec 2026
Watch from 19 Dec: [Advanced PostgreSQL / SQL: window functions, CTEs, JSONB (pick one playlist and finish it)](https://www.youtube.com/results?search_query=PostgreSQL+advanced+SQL+window+functions+CTE+JSONB+full+course&sp=EgIQAw%3D%3D)
Extra reading (optional): The Art of PostgreSQL (Fontaine); Modern SQL (modern-sql.com); PostgreSQL docs: SQL Language

- 19 Dec: CTEs and recursive CTEs (trees and graphs in SQL)
- 21 Dec: Window functions I: ranking and partitions
- 22 Dec: Window functions II: frames, lag/lead, running totals
- 23 Dec: LATERAL joins, generate_series, set-returning functions
- 24 Dec: GROUPING SETS, ROLLUP, CUBE, ordered-set and custom aggregates
- 25 Dec: JSONB: operators, jsonpath, indexing
- 26 Dec: Arrays, ranges, enums, composite and domain types
- 28 Dec: Full-text search: tsvector, ranking, pg_trgm
- 29 Dec: Views, materialized views, generated columns
- 30 Dec: PL/pgSQL functions, procedures, triggers
- 31 Dec: Build: analytics schema with 15 business queries on a real dataset

### Schema design and transactions: 01 Jan 2027 to 09 Jan 2027
Watch from 01 Jan: [CMU Intro to Database Systems (Andy Pavlo)](https://www.youtube.com/results?search_query=CMU+15-445+Intro+to+Database+Systems+Andy+Pavlo&sp=EgIQAw%3D%3D)
Extra reading (optional): Designing Data-Intensive Applications (Kleppmann) ch. 2-3, 7; PostgreSQL docs: Concurrency Control; Database System Concepts (normalization chapters)

- 01 Jan: Normalization 1NF to BCNF and deliberate denormalization
- 02 Jan: Modeling: ER to schema, many-to-many, soft deletes, temporal data
- 04 Jan: Multi-tenant schemas and audit-log patterns
- 05 Jan: ACID and isolation levels, demonstrated with two live sessions
- 06 Jan: MVCC internals: xmin/xmax, snapshots, tuple visibility
- 07 Jan: Locking: row locks, advisory locks, SKIP LOCKED, deadlocks
- 08 Jan: VACUUM, autovacuum, bloat, HOT updates
- 09 Jan: Partitioning: range, list, hash

### Indexing and performance: 11 Jan 2027 to 19 Jan 2027
Watch from 11 Jan: [CMU Intro to Database Systems (Andy Pavlo)](https://www.youtube.com/results?search_query=CMU+15-445+Intro+to+Database+Systems+Andy+Pavlo&sp=EgIQAw%3D%3D)
Extra reading (optional): Use The Index, Luke (free); PostgreSQL 14 Internals (Rogov, free PDF); PostgreSQL docs: Performance Tips; pganalyze blog

- 11 Jan: B-tree internals; composite, partial, covering indexes
- 12 Jan: Reading EXPLAIN (ANALYZE, BUFFERS) plans
- 13 Jan: Planner statistics, ANALYZE, cardinality misestimates
- 14 Jan: Join algorithms: nested loop, hash, merge
- 15 Jan: GIN, GiST, BRIN, SP-GiST: when each wins
- 16 Jan: Query rewriting, anti-patterns, pg_stat_statements
- 18 Jan: Config tuning: shared_buffers, work_mem, WAL settings
- 19 Jan: Build: optimize 5 slow queries on a 10M-row table from seconds to milliseconds

### Operations and ML integration: 20 Jan 2027 to 28 Jan 2027
Watch from 20 Jan: [PostgreSQL videos (Hussein Nasser)](https://www.youtube.com/results?search_query=Hussein+Nasser+PostgreSQL&sp=EgIQAw%3D%3D)
Extra reading (optional): PostgreSQL docs: Server Administration; pgvector README; Crunchy Data and pganalyze tutorials

- 20 Jan: Roles, privileges, row-level security
- 21 Jan: Backup and restore: pg_dump, pg_basebackup, PITR with WAL archiving
- 22 Jan: Replication (streaming, logical), failover concepts, PgBouncer
- 23 Jan: Postgres from Python: psycopg 3, SQLAlchemy 2.0, COPY bulk loading
- 25 Jan: pgvector: embeddings, HNSW vs IVFFlat, hybrid search
- 26 Jan: Postgres as a feature store; pandas to Postgres at scale
- 27 Jan: Extensions: PostGIS, TimescaleDB, pg_cron
- 28 Jan: Capstone: semantic search service on Postgres + pgvector

### Analytics engineering: 29 Jan 2027 to 04 Feb 2027
Watch from 29 Jan: [Data Engineering Zoomcamp (DataTalks.Club)](https://www.youtube.com/results?search_query=DataTalks.Club+Data+Engineering+Zoomcamp&sp=EgIQAw%3D%3D)
Extra reading (optional): Designing Data-Intensive Applications ch. 3, 10; The Data Warehouse Toolkit (Kimball); DuckDB and dbt docs

- 29 Jan: OLTP vs OLAP, columnar storage, star and snowflake schemas
- 30 Jan: DuckDB and Parquet for local analytics
- 01 Feb: dbt: models, tests, lineage
- 02 Feb: ELT pipeline orchestrated with Airflow or Prefect
- 03 Feb: Slowly changing dimensions and incremental loads
- 04 Feb: Build: end-to-end warehouse for one dataset with a dashboard

## AI / ML

### Phase 1: Math for ML: 06 Dec 2026 to 12 Feb 2027
Watch from 06 Dec: [Machine Learning for Everybody (Kylie Ying, freeCodeCamp)](https://www.youtube.com/results?search_query=Machine+Learning+for+Everybody+Kylie+Ying+freeCodeCamp&sp=EgIQAw%3D%3D)
Watch from 08 Dec: [Essence of Linear Algebra (3Blue1Brown)](https://www.youtube.com/results?search_query=3Blue1Brown+Essence+of+Linear+Algebra&sp=EgIQAw%3D%3D)
Watch from 16 Dec: [MIT 18.06 Linear Algebra (Gilbert Strang)](https://www.youtube.com/results?search_query=MIT+18.06+Linear+Algebra+Gilbert+Strang&sp=EgIQAw%3D%3D)
Watch from 28 Dec: [Essence of Calculus (3Blue1Brown)](https://www.youtube.com/results?search_query=3Blue1Brown+Essence+of+Calculus&sp=EgIQAw%3D%3D)
Watch from 06 Jan: [Statistics Fundamentals (StatQuest, Josh Starmer)](https://www.youtube.com/results?search_query=StatQuest+Statistics+Fundamentals&sp=EgIQAw%3D%3D)
Watch from 03 Feb: [Convex Optimization EE364A (Stephen Boyd, Stanford)](https://www.youtube.com/results?search_query=Stanford+EE364A+Convex+Optimization+Stephen+Boyd&sp=EgIQAw%3D%3D)
Extra reading (optional): Mathematics for Machine Learning (Deisenroth, free PDF); MIT 18.06 (Strang); 3Blue1Brown Essence of Linear Algebra and Calculus; Harvard Stat 110 (Blitzstein); Khan Academy and StatQuest for any gap

- 06 Dec: Data as numbers: features, labels and a train/test split on a tiny dataset
- 07 Dec: Your first model: fit and predict with scikit-learn (LinearRegression, k-NN) on a toy dataset
- 08 Dec: Math refreshed gently: functions, slopes, sums, logs and exponentials
- 09 Dec: Vectors and matrices as data: arithmetic by hand and in NumPy (2 days)
- 11 Dec: Vectors, norms, inner products, geometry of linear maps (2 days)
- 14 Dec: Matrix multiplication, rank, column space, null space (2 days)
- 16 Dec: Linear systems and LU/QR decompositions (2 days)
- 18 Dec: Eigenvalues, eigenvectors, diagonalization (2 days)
- 21 Dec: SVD and low-rank approximation (2 days)
- 23 Dec: Projections and least squares as geometry (2 days)
- 25 Dec: PCA derived from first principles (2 days)
- 28 Dec: Derivatives: slope intuition, rules and a numerical derivative in code (2 days)
- 30 Dec: Gradients, directional derivatives, multivariable calculus (2 days)
- 01 Jan: Chain rule, Jacobians, Hessians (2 days)
- 04 Jan: Matrix calculus: gradients of common ML losses (2 days)
- 06 Jan: Descriptive statistics: mean, median, variance, histograms (2 days)
- 08 Jan: Counting and basic probability: events, dice, coins and simulations (2 days)
- 11 Jan: Probability: axioms, conditioning, Bayes (2 days)
- 13 Jan: Random variables, expectation, variance, covariance (2 days)
- 15 Jan: Key distributions: Bernoulli, Binomial, Gaussian, Poisson, Beta, Dirichlet (2 days)
- 18 Jan: Multivariate Gaussian (2 days)
- 20 Jan: LLN, CLT, concentration inequalities (2 days)
- 22 Jan: MLE and MAP, and how they produce loss functions (2 days)
- 25 Jan: Information theory: entropy, KL divergence, cross-entropy, mutual information (2 days)
- 27 Jan: Estimators, bias-variance, confidence intervals (2 days)
- 29 Jan: Hypothesis testing, multiple comparisons, A/B test basics (2 days)
- 01 Feb: Bayesian inference and conjugate priors (2 days)
- 03 Feb: Convex optimization, gradient descent convergence (2 days)
- 05 Feb: Lagrange multipliers, KKT, duality (2 days)
- 08 Feb: SGD, momentum, Adam: implement each (2 days)
- 10 Feb: Markov chains and MCMC (Metropolis-Hastings) (2 days)
- 12 Feb: Linear regression three ways: normal equation, GD, SGD

### Phase 2: Classical machine learning: 13 Feb 2027 to 04 May 2027
Watch from 13 Feb: [Machine Learning playlist (StatQuest, Josh Starmer)](https://www.youtube.com/results?search_query=StatQuest+Machine+Learning+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): ISLP (An Introduction to Statistical Learning with Python, free); Hands-On ML 3e (Géron); Stanford CS229 notes; Probabilistic Machine Learning: An Introduction (Murphy, free); scikit-learn user guide

- 13 Feb: ML workflow: splits, leakage, sklearn pipelines (2 days)
- 16 Feb: Linear regression in depth: assumptions, diagnostics, statsmodels (2 days)
- 18 Feb: Regularization: ridge, lasso, elastic net (2 days)
- 20 Feb: Logistic regression and softmax from scratch (2 days)
- 23 Feb: Evaluation: precision/recall, ROC-AUC, PR curves, log loss, calibration (2 days)
- 25 Feb: Cross-validation: stratified, grouped, time-series splits (2 days)
- 27 Feb: Feature engineering: encodings, scaling, interactions, target encoding (2 days)
- 02 Mar: Missing and imbalanced data: class weights, SMOTE, thresholding (2 days)
- 04 Mar: k-NN, distance metrics, curse of dimensionality (2 days)
- 06 Mar: Naive Bayes, LDA, QDA: generative vs discriminative (2 days)
- 09 Mar: SVM I: max margin and hinge loss (2 days)
- 11 Mar: SVM II: kernels and the dual form (2 days)
- 13 Mar: Decision trees from scratch: Gini, entropy, pruning (2 days)
- 16 Mar: Bagging and random forests, OOB error (2 days)
- 18 Mar: Gradient boosting derived as functional gradient descent (2 days)
- 20 Mar: XGBoost, LightGBM, CatBoost: internals and tuning (2 days)
- 23 Mar: Hyperparameter search: random, Bayesian (Optuna) (2 days)
- 25 Mar: Interpretation: permutation importance, PDP, SHAP, LIME (2 days)
- 27 Mar: Clustering: k-means, k-means++, evaluation (2 days)
- 30 Mar: Gaussian mixtures and the EM algorithm (2 days)
- 01 Apr: Hierarchical, DBSCAN, spectral clustering (2 days)
- 03 Apr: t-SNE, UMAP, manifold learning (2 days)
- 06 Apr: Anomaly detection: isolation forest, one-class SVM (2 days)
- 08 Apr: Time series: stationarity, ARIMA, exponential smoothing (2 days)
- 10 Apr: Time series with ML: lag features, walk-forward validation (2 days)
- 13 Apr: Recommender systems: collaborative filtering, matrix factorization (2 days)
- 15 Apr: Learning to rank: LambdaMART (2 days)
- 17 Apr: Probabilistic graphical models: Bayesian networks, HMMs (2 days)
- 20 Apr: Gaussian processes and Bayesian optimization (2 days)
- 22 Apr: Causal inference: confounding, propensity scores, uplift (2 days)
- 24 Apr: Experiment design: power, sequential testing (2 days)
- 27 Apr: Statistical learning theory: VC dimension, generalization bounds (2 days)
- 29 Apr: Ensembling: stacking, blending, Kaggle tabular tricks (2 days)
- 01 May: Project 1/3: Kaggle tabular competition, EDA and baseline
- 03 May: Project 2/3: feature engineering and model zoo
- 04 May: Project 3/3: ensembling, error analysis, GitHub write-up

### Phase 3: Deep learning: 05 May 2027 to 07 Jul 2027
Watch from 05 May: [Neural Networks: Zero to Hero (Andrej Karpathy)](https://www.youtube.com/results?search_query=Andrej+Karpathy+Neural+Networks+Zero+to+Hero&sp=EgIQAw%3D%3D)
Watch from 28 May: [CS231n Convolutional Neural Networks for Visual Recognition (Stanford)](https://www.youtube.com/results?search_query=Stanford+CS231n+Convolutional+Neural+Networks+for+Visual+Recognition&sp=EgIQAw%3D%3D)
Watch from 07 Jun: [Neural Networks: Zero to Hero (Andrej Karpathy), "Let's build GPT"](https://www.youtube.com/results?search_query=Andrej+Karpathy+Let%27s+build+GPT+from+scratch&sp=EgIQAw%3D%3D)
Watch from 19 Jun: [MIT 6.S191 Introduction to Deep Learning](https://www.youtube.com/results?search_query=MIT+6.S191+Introduction+to+Deep+Learning&sp=EgIQAw%3D%3D)
Extra reading (optional): Karpathy Neural Networks: Zero to Hero; d2l.ai; Understanding Deep Learning (Prince, free); Stanford CS231n; PyTorch tutorials; Deep Learning (Goodfellow et al.), selected chapters

- 05 May: One neuron by hand: weights, bias, activation on a tiny dataset
- 06 May: Perceptron, MLP, universal approximation, forward pass in NumPy (2 days)
- 08 May: Backpropagation: derive it and build a micrograd-style autograd engine (2 days)
- 11 May: Loss functions, activations, initialization (Xavier, He) (2 days)
- 13 May: PyTorch fundamentals: tensors, autograd, devices (2 days)
- 15 May: nn.Module, Dataset/DataLoader, training loop, checkpointing (2 days)
- 18 May: Optimizers: SGD, momentum, RMSprop, Adam, AdamW; schedules and warmup (2 days)
- 20 May: Regularization: dropout, weight decay, early stopping, label smoothing (2 days)
- 22 May: Normalization: BatchNorm, LayerNorm, GroupNorm (2 days)
- 25 May: Debugging training: Karpathy's recipe, overfit one batch, gradient checks (2 days)
- 27 May: Experiment tracking with Weights & Biases; reproducibility
- 28 May: Convolutions: arithmetic, receptive fields, conv from scratch (2 days)
- 31 May: CNN architectures: LeNet, VGG, ResNet and skip connections (2 days)
- 02 Jun: Modern CNNs and transfer learning: EfficientNet, ConvNeXt (2 days)
- 04 Jun: Project 1/2: custom image classifier, data pipeline and baseline
- 05 Jun: Project 2/2: fine-tuning, error analysis, Gradio demo
- 07 Jun: RNNs, vanishing gradients, LSTM, GRU (2 days)
- 09 Jun: Seq2seq and attention (2 days)
- 11 Jun: Self-attention, multi-head attention, positional encodings (2 days)
- 14 Jun: The transformer block built from scratch in PyTorch (2 days)
- 16 Jun: Project 1/3: character-level GPT in the style of nanoGPT, data and model
- 17 Jun: Project 2/3: training loop and sampling
- 18 Jun: Project 3/3: scale up, ablations, write-up
- 19 Jun: Embeddings: word2vec, GloVe, learned embeddings (2 days)
- 22 Jun: Autoencoders and VAEs (derive the ELBO) (2 days)
- 24 Jun: GANs: training dynamics, WGAN (2 days)
- 26 Jun: Diffusion models: DDPM derivation and implementation (2 days)
- 29 Jun: Mixed precision, gradient accumulation, torch.compile (2 days)
- 01 Jul: Distributed training: DDP, FSDP, DeepSpeed concepts, GPU memory math (2 days)
- 03 Jul: Graph neural networks: message passing, GCN, GAT (2 days)
- 06 Jul: Self-supervised and contrastive learning: SimCLR, MoCo (2 days)

### Phase 4: NLP and LLMs: 08 Jul 2027 to 03 Sep 2027
Watch from 08 Jul: [CS224N NLP with Deep Learning (Stanford)](https://www.youtube.com/results?search_query=Stanford+CS224N+NLP+with+Deep+Learning&sp=EgIQAw%3D%3D)
Watch from 21 Jul: [CS336 Language Modeling from Scratch (Stanford)](https://www.youtube.com/results?search_query=Stanford+CS336+Language+Modeling+from+Scratch&sp=EgIQAw%3D%3D)
Watch from 02 Aug: [Deep Dive into LLMs like ChatGPT (Andrej Karpathy)](https://www.youtube.com/results?search_query=Andrej+Karpathy+Deep+Dive+into+LLMs+like+ChatGPT&sp=EgIQAw%3D%3D)
Watch from 11 Aug: [RAG From Scratch (LangChain, Lance Martin)](https://www.youtube.com/results?search_query=RAG+From+Scratch+LangChain+Lance+Martin&sp=EgIQAw%3D%3D)
Extra reading (optional): Stanford CS224N; Stanford CS336 (LLMs from scratch); Build a Large Language Model From Scratch (Raschka); Hugging Face LLM course; Speech and Language Processing (Jurafsky, Martin); NLP with Transformers (Tunstall et al.)

- 08 Jul: Text as data: strings, bag-of-words and a first text classifier
- 09 Jul: Tokenization: BPE, WordPiece, SentencePiece (write a BPE tokenizer) (2 days)
- 12 Jul: Classical NLP: TF-IDF, BM25, n-gram LMs, perplexity (2 days)
- 14 Jul: BERT, GPT, T5: encoders, decoders, encoder-decoders (2 days)
- 16 Jul: Hugging Face ecosystem: transformers, datasets, tokenizers, Trainer (2 days)
- 19 Jul: Fine-tuning for classification, NER, QA (2 days)
- 21 Jul: Scaling laws, compute-optimal training, data curation (2 days)
- 23 Jul: Pretraining pipeline: cleaning, dedup, packing, training a small LM (2 days)
- 26 Jul: Modern LLM architecture: RoPE, GQA, RMSNorm, SwiGLU, MoE (2 days)
- 28 Jul: Decoding: greedy, beam, top-k/top-p, temperature, constrained decoding (2 days)
- 30 Jul: Inference optimization: KV cache, quantization, vLLM, speculative decoding (2 days)
- 02 Aug: Supervised fine-tuning and chat templates (2 days)
- 04 Aug: LoRA and QLoRA: fine-tune a 7B model on one GPU (2 days)
- 06 Aug: Preference optimization: RLHF, PPO, DPO, GRPO (2 days)
- 09 Aug: LLM evaluation: benchmarks, LLM-as-judge, contamination (2 days)
- 11 Aug: Prompting, structured outputs, function calling (2 days)
- 13 Aug: RAG I: chunking, embeddings, vector search with pgvector (2 days)
- 16 Aug: RAG II: hybrid search, reranking, query rewriting (2 days)
- 18 Aug: RAG III: evaluation (Ragas), failure analysis, GraphRAG overview (2 days)
- 20 Aug: Agents: ReAct, tool use, planning, memory (build one from scratch) (2 days)
- 23 Aug: Multi-agent systems, MCP, orchestration, guardrails (2 days)
- 25 Aug: Project 1/3: production RAG app, ingestion and retrieval on Postgres
- 26 Aug: Project 2/3: generation, evaluation harness
- 27 Aug: Project 3/3: FastAPI, Docker, eval report
- 28 Aug: Multimodal models: CLIP, vision-language models (2 days)
- 31 Aug: Speech: Whisper, ASR and TTS basics
- 01 Sep: LLM security: prompt injection, jailbreaks, data leakage
- 02 Sep: Project 1/2: domain fine-tune of a small LLM, data and training
- 03 Sep: Project 2/2: evaluation and write-up

### Phase 5: Vision, RL and specialization: 04 Sep 2027 to 28 Sep 2027
Watch from 04 Sep: [CS231n (Stanford)](https://www.youtube.com/results?search_query=Stanford+CS231n+Convolutional+Neural+Networks+for+Visual+Recognition&sp=EgIQAw%3D%3D)
Watch from 14 Sep: [Reinforcement Learning Lectures (David Silver, DeepMind)](https://www.youtube.com/results?search_query=David+Silver+Reinforcement+Learning+course&sp=EgIQAw%3D%3D)
Watch from 24 Sep: [Search for today's topic (no single course)](https://www.youtube.com/results?search_query=Uncertainty+in+deep+learning+conformal+prediction+responsible+AI&sp=EgIQAw%3D%3D)
Extra reading (optional): Stanford CS231n; Computer Vision: Algorithms and Applications (Szeliski, free); Sutton and Barto (free); OpenAI Spinning Up; Hugging Face Deep RL course

- 04 Sep: Classical CV with OpenCV: filters, features, geometry (2 days)
- 07 Sep: Object detection: R-CNN family, YOLO, mAP (2 days)
- 09 Sep: Segmentation: U-Net, Mask R-CNN, SAM (2 days)
- 11 Sep: Vision transformers: ViT, Swin, DINOv2 (2 days)
- 14 Sep: RL foundations: MDPs, Bellman equations, dynamic programming (2 days)
- 16 Sep: Monte Carlo and TD learning, Q-learning (2 days)
- 18 Sep: Deep Q-Networks (2 days)
- 21 Sep: Policy gradients: REINFORCE, actor-critic, PPO from scratch (2 days)
- 23 Sep: Project: train an RL agent on a Gymnasium environment
- 24 Sep: Uncertainty in deep learning: MC dropout, ensembles, conformal prediction (2 days)
- 27 Sep: Responsible AI: fairness metrics, bias audits, model cards
- 28 Sep: Pick your specialization and plan an 8-week deep dive

### Phase 6: MLOps, systems and capstone: 29 Sep 2027 to 06 Nov 2027
Watch from 29 Sep: [MLOps Zoomcamp (DataTalks.Club)](https://www.youtube.com/results?search_query=DataTalks.Club+MLOps+Zoomcamp&sp=EgIQAw%3D%3D)
Extra reading (optional): Designing Machine Learning Systems (Chip Huyen); Made With ML; Full Stack Deep Learning; MLOps Zoomcamp (DataTalks.Club); Google Rules of Machine Learning

- 29 Sep: ML system design: requirements, data, features, serving, monitoring (2 days)
- 01 Oct: Data pipelines, orchestration, data validation (Pandera, Great Expectations) (2 days)
- 04 Oct: Experiment and model management: MLflow, DVC, model registry (2 days)
- 06 Oct: Model serving: FastAPI, batching, ONNX, Triton (2 days)
- 08 Oct: Containers and Kubernetes basics for ML (2 days)
- 11 Oct: CI/CD for ML: tests for data and models (2 days)
- 13 Oct: Cloud ML: SageMaker or Vertex AI, cost control (2 days)
- 15 Oct: Monitoring: data drift, concept drift, alerting (Evidently) (2 days)
- 18 Oct: Feature stores and online/offline consistency (2 days)
- 20 Oct: GPU programming mental model: CUDA basics, Triton kernels, profiling (2 days)
- 22 Oct: Scaling data: Spark, Polars, DuckDB, Ray (2 days)
- 25 Oct: Open source contribution: from reading the issue tracker to your first PR
- 26 Oct: Capstone 1: problem, metrics, system diagram
- 27 Oct: Capstone 2: data collection and baseline
- 28 Oct: Capstone 3: modeling iteration
- 29 Oct: Capstone 4: modeling iteration and evaluation
- 30 Oct: Capstone 5: serving API
- 01 Nov: Capstone 6: monitoring and CI/CD
- 02 Nov: Capstone 7: technical blog post and README
- 03 Nov: Interview prep: ML fundamentals and derivations
- 04 Nov: Interview prep: deep learning and LLM questions
- 05 Nov: Interview prep: ML system design mock
- 06 Nov: Portfolio: polish GitHub, resume, LinkedIn

## DSA (C++ AND PYTHON)

### Foundations (Easy first, then Medium): 06 Dec 2026 to 22 Dec 2026
Watch from 06 Dec: [Striver's A2Z DSA Course (take U forward, C++)](https://www.youtube.com/results?search_query=take+U+forward+Striver+A2Z+DSA+Course+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode roadmap (neetcode.io); cp-algorithms.com; CLRS as reference; C++ STL and Python collections docs

- 06 Dec: Warm-up: arrays and strings in C++ and Python (all Easy) | 1480 Running Sum of 1d Array; 217 Contains Duplicate; 242 Valid Anagram
- 07 Dec: Hash maps and sets (unordered_map vs dict) | 1 Two Sum; 49 Group Anagrams; 128 Longest Consecutive Sequence
- 08 Dec: Prefix sums and array tricks | 303 Range Sum Query - Immutable; 238 Product of Array Except Self; 560 Subarray Sum Equals K
- 09 Dec: Two pointers I | 125 Valid Palindrome; 167 Two Sum II - Input Array Is Sorted; 15 3Sum
- 10 Dec: Two pointers II | 283 Move Zeroes; 11 Container With Most Water; 42 Trapping Rain Water
- 11 Dec: Sliding window I | 121 Best Time to Buy and Sell Stock; 3 Longest Substring Without Repeating Characters; 424 Longest Repeating Character Replacement
- 12 Dec: Sliding window II | 567 Permutation in String; 438 Find All Anagrams in a String; 76 Minimum Window Substring
- 14 Dec: Stacks | 20 Valid Parentheses; 155 Min Stack; 739 Daily Temperatures
- 15 Dec: Monotonic stacks | 496 Next Greater Element I; 853 Car Fleet; 84 Largest Rectangle in Histogram
- 16 Dec: Queues and monotonic deque | 232 Implement Queue using Stacks; 933 Number of Recent Calls; 239 Sliding Window Maximum
- 17 Dec: Binary search basics | 704 Binary Search; 35 Search Insert Position; 74 Search a 2D Matrix
- 18 Dec: Binary search on rotated arrays and structures | 153 Find Minimum in Rotated Sorted Array; 33 Search in Rotated Sorted Array; 981 Time Based Key-Value Store
- 19 Dec: Binary search on the answer | 875 Koko Eating Bananas; 1011 Capacity To Ship Packages Within D Days; 4 Median of Two Sorted Arrays
- 21 Dec: Sorting, comparators, partitioning | 912 Sort an Array; 75 Sort Colors; 179 Largest Number
- 22 Dec: Recursion and divide and conquer | 344 Reverse String; 50 Pow(x, n); 169 Majority Element

### Linked lists: 23 Dec 2026 to 25 Dec 2026
Watch from 23 Dec: [Striver's A2Z DSA Course: Linked List (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Linked+List+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode roadmap; CLRS ch. 10

- 23 Dec: Reversal and pointer manipulation | 206 Reverse Linked List; 21 Merge Two Sorted Lists; 141 Linked List Cycle
- 24 Dec: Fast/slow pointers and rearrangement | 143 Reorder List; 19 Remove Nth Node From End of List; 142 Linked List Cycle II
- 25 Dec: Design with linked lists | 138 Copy List with Random Pointer; 146 LRU Cache; 25 Reverse Nodes in k-Group

### Trees (new topic: go deep, implement everything in both languages): 26 Dec 2026 to 06 Jan 2027
Watch from 26 Dec: [Striver's Binary Trees series (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Binary+Trees+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode roadmap; CLRS ch. 12-13; Striver's tree playlist; cp-algorithms.com

- 26 Dec: Binary tree structure and DFS traversals, recursive and iterative | 94 Binary Tree Inorder Traversal; 104 Maximum Depth of Binary Tree; 226 Invert Binary Tree
- 28 Dec: BFS and level-order variants | 102 Binary Tree Level Order Traversal; 199 Binary Tree Right Side View; 103 Binary Tree Zigzag Level Order Traversal
- 29 Dec: Tree recursion: return values vs globals | 543 Diameter of Binary Tree; 110 Balanced Binary Tree; 124 Binary Tree Maximum Path Sum
- 30 Dec: Comparing trees and subtrees | 100 Same Tree; 572 Subtree of Another Tree; 101 Symmetric Tree
- 31 Dec: BST properties and operations | 98 Validate Binary Search Tree; 700 Search in a Binary Search Tree; 450 Delete Node in a BST
- 01 Jan: Inorder tricks and BST iterators | 230 Kth Smallest Element in a BST; 173 Binary Search Tree Iterator; 235 Lowest Common Ancestor of a BST
- 02 Jan: LCA, paths, root-to-leaf problems | 236 Lowest Common Ancestor of a Binary Tree; 112 Path Sum; 437 Path Sum III
- 04 Jan: Constructing trees | 105 Construct Binary Tree from Preorder and Inorder Traversal; 106 Construct Binary Tree from Inorder and Postorder Traversal; 108 Convert Sorted Array to Binary Search Tree
- 05 Jan: Serialization, flattening, Morris traversal | 297 Serialize and Deserialize Binary Tree; 114 Flatten Binary Tree to Linked List; 1448 Count Good Nodes in Binary Tree
- 06 Jan: Self-balancing trees: AVL rotations (implement AVL in C++) | 1382 Balance a Binary Search Tree; 1305 All Elements in Two Binary Search Trees; 897 Increasing Order Search Tree

### Tries and heaps: 07 Jan 2027 to 11 Jan 2027
Watch from 07 Jan: [Striver's A2Z DSA Course: Heaps and Tries (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Heap+Trie+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode roadmap; CLRS ch. 6

- 07 Jan: Trie | 208 Implement Trie; 211 Design Add and Search Words Data Structure; 212 Word Search II
- 08 Jan: Heaps and priority queues (heapq vs priority_queue) | 703 Kth Largest Element in a Stream; 1046 Last Stone Weight; 973 K Closest Points to Origin
- 09 Jan: Top-K and two-heap patterns | 295 Find Median from Data Stream; 621 Task Scheduler; 355 Design Twitter
- 11 Jan: Merging and scheduling with heaps | 23 Merge k Sorted Lists; 767 Reorganize String; 502 IPO

### Backtracking: 12 Jan 2027 to 15 Jan 2027
Watch from 12 Jan: [Striver's Recursion and Backtracking series (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Recursion+Backtracking+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode roadmap; Striver recursion/backtracking sheet

- 12 Jan: Subsets and combinations | 78 Subsets; 90 Subsets II; 39 Combination Sum
- 13 Jan: Permutations and pruning | 46 Permutations; 47 Permutations II; 40 Combination Sum II
- 14 Jan: Grid, word and partition search | 79 Word Search; 131 Palindrome Partitioning; 17 Letter Combinations of a Phone Number
- 15 Jan: Constraint satisfaction | 51 N-Queens; 37 Sudoku Solver; 93 Restore IP Addresses

### Graphs (new topic: go deep, implement everything in both languages): 16 Jan 2027 to 01 Feb 2027
Watch from 16 Jan: [Striver's Graph Series (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Graph+Series+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode graph section; CLRS ch. 20-24; cp-algorithms.com; Striver graph series

- 16 Jan: Representations, BFS and DFS in C++ and Python | 1971 Find if Path Exists in Graph; 997 Find the Town Judge; 133 Clone Graph
- 18 Jan: Grid graphs: flood fill and islands | 200 Number of Islands; 695 Max Area of Island; 463 Island Perimeter
- 19 Jan: Multi-source BFS | 994 Rotting Oranges; 1091 Shortest Path in Binary Matrix; 542 01 Matrix
- 20 Jan: Boundary and reverse flood fill | 417 Pacific Atlantic Water Flow; 130 Surrounded Regions; 1020 Number of Enclaves
- 21 Jan: Cycle detection, directed and undirected | 207 Course Schedule; 802 Find Eventual Safe States
- 22 Jan: Topological sort: Kahn and DFS | 210 Course Schedule II; 953 Verifying an Alien Dictionary; 310 Minimum Height Trees
- 23 Jan: Bipartite graphs and coloring | 785 Is Graph Bipartite?; 886 Possible Bipartition
- 25 Jan: Union-Find with rank and path compression | 684 Redundant Connection; 721 Accounts Merge; 990 Satisfiability of Equality Equations
- 26 Jan: Unweighted shortest paths and word graphs | 127 Word Ladder; 752 Open the Lock; 433 Minimum Genetic Mutation
- 27 Jan: Dijkstra | 743 Network Delay Time; 1631 Path With Minimum Effort; 778 Swim in Rising Water
- 28 Jan: Bellman-Ford and BFS with state | 787 Cheapest Flights Within K Stops; 1129 Shortest Path with Alternating Colors
- 29 Jan: Minimum spanning trees: Kruskal and Prim | 1584 Min Cost to Connect All Points; 1489 Find Critical and Pseudo-Critical Edges in MST
- 30 Jan: Floyd-Warshall and weighted relations | 1334 Find the City With the Smallest Number of Neighbors; 399 Evaluate Division
- 01 Feb: Eulerian paths, bridges, SCC (Tarjan, Kosaraju) | 332 Reconstruct Itinerary; 1192 Critical Connections in a Network

### Dynamic programming: 02 Feb 2027 to 18 Feb 2027
Watch from 02 Feb: [Striver's Dynamic Programming series (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Dynamic+Programming+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode DP section; Errichto and Striver DP series; CLRS ch. 14; Atcoder DP contest (practice set)

- 02 Feb: From recursion to memoization to tabulation | 70 Climbing Stairs; 509 Fibonacci Number; 746 Min Cost Climbing Stairs
- 03 Feb: 1D DP I | 198 House Robber; 213 House Robber II; 91 Decode Ways
- 04 Feb: 1D DP II | 322 Coin Change; 139 Word Break; 152 Maximum Product Subarray
- 05 Feb: LIS and its patterns | 300 Longest Increasing Subsequence; 673 Number of Longest Increasing Subsequence; 354 Russian Doll Envelopes
- 06 Feb: Palindromic DP | 5 Longest Palindromic Substring; 647 Palindromic Substrings; 516 Longest Palindromic Subsequence
- 08 Feb: 0/1 knapsack | 416 Partition Equal Subset Sum; 494 Target Sum; 474 Ones and Zeroes
- 09 Feb: Unbounded knapsack | 518 Coin Change II; 377 Combination Sum IV; 279 Perfect Squares
- 10 Feb: Grid DP | 62 Unique Paths; 64 Minimum Path Sum; 221 Maximal Square
- 11 Feb: 2D string DP | 1143 Longest Common Subsequence; 72 Edit Distance; 115 Distinct Subsequences
- 12 Feb: Hard string DP | 97 Interleaving String; 10 Regular Expression Matching; 44 Wildcard Matching
- 13 Feb: State-machine DP (stocks) | 121 Best Time to Buy and Sell Stock; 309 Best Time to Buy and Sell Stock with Cooldown; 188 Best Time to Buy and Sell Stock IV
- 15 Feb: Interval DP | 312 Burst Balloons; 1547 Minimum Cost to Cut a Stick; 96 Unique Binary Search Trees
- 16 Feb: DP on trees | 337 House Robber III; 968 Binary Tree Cameras; 834 Sum of Distances in Tree
- 17 Feb: Bitmask DP | 698 Partition to K Equal Sum Subsets; 847 Shortest Path Visiting All Nodes; 1125 Smallest Sufficient Team
- 18 Feb: DP optimization and digit DP | 233 Number of Digit One; 1235 Maximum Profit in Job Scheduling; 329 Longest Increasing Path in a Matrix

### Greedy, intervals, math, bits: 19 Feb 2027 to 25 Feb 2027
Watch from 19 Feb: [Striver's A2Z DSA Course: Greedy (take U forward)](https://www.youtube.com/results?search_query=take+U+forward+Striver+Greedy+Algorithms+playlist&sp=EgIQAw%3D%3D)
Extra reading (optional): NeetCode roadmap; cp-algorithms.com

- 19 Feb: Greedy I | 53 Maximum Subarray; 55 Jump Game; 45 Jump Game II
- 20 Feb: Greedy II | 134 Gas Station; 763 Partition Labels; 135 Candy
- 22 Feb: Intervals | 56 Merge Intervals; 57 Insert Interval; 435 Non-overlapping Intervals
- 23 Feb: Number theory: gcd, sieve, modular arithmetic | 204 Count Primes; 43 Multiply Strings; 202 Happy Number
- 24 Feb: Bit manipulation | 136 Single Number; 191 Number of 1 Bits; 338 Counting Bits
- 25 Feb: Matrix and simulation | 48 Rotate Image; 54 Spiral Matrix; 73 Set Matrix Zeroes

### Advanced structures and design: 26 Feb 2027 to 03 Mar 2027
Watch from 26 Feb: [Data Structures Easy to Advanced (William Fiset)](https://www.youtube.com/results?search_query=William+Fiset+Data+Structures+Easy+to+Advanced+Course&sp=EgIQAw%3D%3D)
Extra reading (optional): cp-algorithms.com; CLRS ch. 14-15; Competitive Programmer's Handbook (Laaksonen, free)

- 26 Feb: Segment tree: point update, range query | 307 Range Sum Query - Mutable; 315 Count of Smaller Numbers After Self; 699 Falling Squares
- 27 Feb: Fenwick tree (BIT) | 493 Reverse Pairs; 1649 Create Sorted Array through Instructions; 327 Count of Range Sum
- 01 Mar: String algorithms: KMP, Z-function, rolling hash | 28 Find the Index of the First Occurrence in a String; 214 Shortest Palindrome; 187 Repeated DNA Sequences
- 02 Mar: Binary lifting and LCA queries | 1483 Kth Ancestor of a Tree Node
- 03 Mar: Design problems | 460 LFU Cache; 380 Insert Delete GetRandom O(1); 432 All O`one Data Structure
