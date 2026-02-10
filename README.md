# 🎯 DeadMatchLock

**A Graph-Based Recommender System for Competitive Match Quality in Deadlock**

> Traditional matchmaking compresses player skill into a single number (MMR/Elo). DeadMatchLock argues that match quality is a function of *playstyle compatibility*, not just skill proximity — and builds a recommender system to prove it.

---

## 🧠 Core Idea

Competitive games like Deadlock have rich, multidimensional player data — hero proficiency, playstyle patterns, item build preferences, damage profiles, souls economy, and more. A single MMR score throws away 95% of the signal that determines whether a match will be balanced and enjoyable.

DeadMatchLock treats matchmaking as a **recommendation problem**:
- **LightGCN** learns player and hero embeddings from a rich interaction graph
- A **Set Transformer** composes team-level representations from individual embeddings
- A **Match Quality Predictor** evaluates whether a proposed match lineup will be balanced or a stomp

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                  Data Layer                      │
│  Deadlock API → Feature Engineering → Parquet   │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│            Match Quality Labeling                │
│  Composite heuristic → {Excellent → Disastrous}  │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│              Graph Construction                   │
│  Players ↔ Heroes ↔ Matches (interaction graph)  │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│           LightGCN Embedding Layer               │
│  Learn latent player & hero representations      │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│         Team Composition Model                    │
│  Set Transformer / DeepSets over team embeddings  │
└──────────────────────┬──────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────┐
│          Match Quality Prediction                 │
│  "Would this match be balanced or a stomp?"       │
└───────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
DeadMatchLock/
├── data/
│   ├── raw/                # Raw API dumps & DB snapshots
│   ├── processed/          # Cleaned Parquet files
│   └── graphs/             # PyG graph objects
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_match_quality_labeling.ipynb
│   ├── 03_graph_construction.ipynb
│   ├── 04_lightgcn_training.ipynb
│   └── 05_composition_model.ipynb
├── src/
│   ├── data/
│   │   ├── fetch.py        # Deadlock API client
│   │   ├── preprocess.py   # Data cleaning & feature engineering
│   │   └── graph.py        # Graph construction for PyG
│   ├── models/
│   │   ├── lightgcn.py     # LightGCN implementation
│   │   ├── set_transformer.py  # Team composition encoder
│   │   └── predictor.py    # Match quality prediction head
│   ├── labeling/
│   │   └── match_quality.py    # Heuristic match quality scorer
│   └── utils/
│       ├── config.py       # Project configuration
│       └── metrics.py      # Evaluation metrics
├── experiments/            # W&B / MLflow experiment logs
├── demo/                   # Streamlit demo app
│   └── app.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## 🛠️ Tech Stack

| Layer | Tool | Purpose |
|---|---|---|
| Data Processing | Polars / Pandas | Feature engineering on large match dumps |
| Data Format | Parquet | Compressed columnar storage |
| GNN Framework | PyTorch Geometric (PyG) | LightGCN implementation |
| Deep Learning | PyTorch | Set Transformer, MLP predictor |
| ML Baselines | Scikit-learn / XGBoost | Match quality classifier, baselines |
| Experiment Tracking | Weights & Biases | Hyperparams, metrics, reproducibility |
| Visualization | Matplotlib / Seaborn | EDA and result plots |
| Demo | Streamlit | Interactive portfolio demo |
| GPU | NVIDIA RTX 5060 Ti 16GB | Local training |

## 📊 Data Source

Match data sourced from [Deadlock API](https://deadlock-api.com/) (community-driven, open source).

Per-match features include: kills, deaths, assists, hero damage, object damage, hero healing, souls, items purchased, hero picks, match duration, team scores, and more.

## 🗺️ Roadmap

- [ ] **Phase 1: Data** — Pull DB snapshots, EDA, understand feature distributions
- [ ] **Phase 2: Labeling** — Build match quality heuristic, validate with manual audit
- [ ] **Phase 3: Graph** — Construct player-hero interaction graph with rich edge/node features
- [ ] **Phase 4: LightGCN** — Train embeddings, evaluate learned representations
- [ ] **Phase 5: Composition** — Team-level model on top of embeddings
- [ ] **Phase 6: Evaluation** — Backtest: "would our system have predicted stomps?"
- [ ] **Phase 7: Demo** — Streamlit app for interactive exploration

## 📄 License

MIT

## 🙏 Acknowledgments

- [Deadlock API](https://deadlock-api.com/) — Community-driven open source game data
- [Statlocker.gg](https://statlocker.gg/) — Match analytics platform
- LightGCN: [He et al., 2020](https://arxiv.org/abs/2002.02126)
