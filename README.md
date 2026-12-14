# Science, Technology & Innovation (STI) Bibliometrics & Knowledge Network Analytics

[![R](https://img.shields.io/badge/R-bibliometrix%20%7C%20igraph-276DC3.svg)](https://www.r-project.org/)
[![Python](https://img.shields.io/badge/Python-NetworkX%20%7C%20LDA%20NLP-blue.svg)](https://www.python.org/)
[![Domain](https://img.shields.io/badge/Domain-Scientometrics%20%26%20STI%20Policy-green.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview
This repository provides a reproducible **Scientometric, Topic Modeling, and Knowledge Network Analytics Pipeline** built in **R** and **Python** to analyze large-scale Science, Technology, and Innovation (STI) research portfolios—with a focus on **digital agriculture, climate-smart food systems, and sustainable energy transitions**.

The framework integrates bibliographic metadata ingestion (compatible with **OpenAlex, Scopus, Web of Science, and Dimensions** exports) with unsupervised NLP topic extraction and policy-weighted network centrality modeling.

---

## Analytical Architecture

```mermaid
flowchart LR
    subgraph Ingestion ["1. Bibliographic & Policy Metadata"]
        API[OpenAlex / Scopus / WoS Exports] --> CORPUS[Standardized STI Corpus]
    end

    subgraph R_Pipeline ["2. R Scientometrics (bibliometrix & igraph)"]
        CORPUS --> BIB[Portfolio Indicators & H-Index]
        CORPUS --> COAUTH[Country Collaboration Network]
        CORPUS --> THEME[Thematic Evolution Map]
    end

    subgraph Python_Pipeline ["3. Python NLP & Graph Analytics"]
        CORPUS --> LDA[LDA Topic Modeling]
        CORPUS --> NETX[Policy-Weighted Concept Network]
        NETX --> CENT[Betweenness & Degree Centrality]
    end
```

---

## Key Capabilities

1. **Scientometric Portfolio & Collaboration Analysis (`R/01_bibliometric_portfolio_analysis.R`):**
   * Leverages `bibliometrix` and `igraph` to evaluate research productivity, citation impact, thematic evolution maps, and international co-authorship topologies across countries and institutions.
2. **Latent Topic Modeling & Policy-Weighted Network Mapping (`python/02_sti_topic_modeling_and_network.py`):**
   * Applies **Latent Dirichlet Allocation (LDA)** (`scikit-learn`) to uncover latent technology clusters from unstructured abstracts and constructs policy-weighted concept co-occurrence graphs (`networkx`) to identify bridging innovations (*betweenness centrality*).

---

## Repository Structure

* `README.md` — Methodological overview and architecture diagram
* `LICENSE` — MIT Open-Source License
* `.gitignore` — Excludes raw bibliographic exports and local cache files
* `R/01_bibliometric_portfolio_analysis.R` — R scientometrics, thematic mapping, and `igraph` centrality script
* `python/02_sti_topic_modeling_and_network.py` — Python LDA topic modeling and `networkx` knowledge graph pipeline
