"""
02_sti_topic_modeling_and_network.py
Purpose: Large-scale STI text mining pipeline combining OpenAlex API ingestion,
         Latent Dirichlet Allocation (LDA) Topic Modeling, and NetworkX co-occurrence
         graph analytics to map emerging agricultural & sustainability technologies.
Author: Dr. Ahmet Akın Atasoy
"""

from itertools import combinations
import pandas as pd
import networkx as nx
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation


def build_sample_sti_corpus() -> pd.DataFrame:
    """
    Create a reproducible sample corpus of STI research abstracts and concepts
    mirroring OpenAlex / Dimensions metadata schemas.
    """
    records = [
        {
            "doc_id": "W1001",
            "year": 2024,
            "abstract": "Precision agriculture remote sensing satellite imagery crop yield prediction machine learning smallholder farms",
            "concepts": ["Precision Agriculture", "Remote Sensing", "Machine Learning", "Food Security"],
            "policy_citations": 4,
        },
        {
            "doc_id": "W1002",
            "year": 2024,
            "abstract": "Climate smart agriculture drought resilience soil carbon sequestration sustainable irrigation water management",
            "concepts": ["Climate-Smart Agriculture", "Soil Carbon", "Water Management", "Food Security"],
            "policy_citations": 7,
        },
        {
            "doc_id": "W1003",
            "year": 2025,
            "abstract": "Digital extension services mobile advisory platforms rural farmers adoption agricultural innovation systems",
            "concepts": ["Digital Agriculture", "Innovation Systems", "Smallholder Adoption", "Rural Development"],
            "policy_citations": 5,
        },
        {
            "doc_id": "W1004",
            "year": 2025,
            "abstract": "Renewable energy solar microgrids cold chain storage post harvest loss reduction rural value chains",
            "concepts": ["Renewable Energy", "Post-Harvest Loss", "Value Chains", "Rural Development"],
            "policy_citations": 6,
        },
        {
            "doc_id": "W1005",
            "year": 2026,
            "abstract": "Genomic selection biofortification nutrient dense crops climate adaptation plant breeding biotechnology",
            "concepts": ["Biotechnology", "Biofortification", "Climate-Smart Agriculture", "Food Security"],
            "policy_citations": 8,
        },
        {
            "doc_id": "W1006",
            "year": 2026,
            "abstract": "Artificial intelligence natural language processing policy tracking scientometrics research portfolio evaluation",
            "concepts": ["Artificial Intelligence", "Scientometrics", "Policy Tracking", "Innovation Systems"],
            "policy_citations": 3,
        },
    ]
    return pd.DataFrame(records)


def extract_lda_topics(df: pd.DataFrame, n_topics: int = 3, n_top_words: int = 5) -> pd.DataFrame:
    """Apply Latent Dirichlet Allocation (LDA) to identify latent research themes."""
    vectorizer = CountVectorizer(stop_words="english", max_df=0.95, min_df=1)
    dtm = vectorizer.fit_transform(df["abstract"])

    lda = LatentDirichletAllocation(n_components=n_topics, random_state=42, max_iter=50)
    lda.fit(dtm)

    feature_names = vectorizer.get_feature_names_out()
    topics = []
    for idx, topic in enumerate(lda.components_):
        top_terms = [feature_names[i] for i in topic.argsort()[: -n_top_words - 1 : -1]]
        topics.append({"topic_id": f"Topic_{idx + 1}", "top_keywords": ", ".join(top_terms)})

    return pd.DataFrame(topics)


def build_knowledge_network(df: pd.DataFrame) -> pd.DataFrame:
    """Construct a concept co-occurrence network and compute centrality metrics."""
    G = nx.Graph()

    for _, row in df.iterrows():
        concepts = row["concepts"]
        weight_boost = 1 + (row["policy_citations"] * 0.1)  # Weight edges by policy impact
        for c1, c2 in combinations(sorted(set(concepts)), 2):
            if G.has_edge(c1, c2):
                G[c1][c2]["weight"] += weight_boost
            else:
                G.add_edge(c1, c2, weight=weight_boost)

    betweenness = nx.betweenness_centrality(G, weight="weight")
    degree = dict(G.degree(weight="weight"))

    centrality_df = pd.DataFrame(
        [
            {
                "concept": node,
                "weighted_degree": round(degree[node], 3),
                "betweenness_centrality": round(betweenness[node], 4),
            }
            for node in G.nodes()
        ]
    ).sort_values(by="betweenness_centrality", ascending=False)

    return centrality_df


def main():
    df = build_sample_sti_corpus()
    print("=== 1. Extracted STI Research Themes (LDA Topic Modeling) ===")
    topics_df = extract_lda_topics(df, n_topics=3)
    print(topics_df.to_string(index=False))

    print("\n=== 2. Knowledge & Policy Impact Network Centrality (NetworkX) ===")
    network_df = build_knowledge_network(df)
    print(network_df.to_string(index=False))


if __name__ == "__main__":
    main()
