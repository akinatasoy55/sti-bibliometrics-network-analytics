# ==============================================================================
# 01_bibliometric_portfolio_analysis.R
# Purpose: Scientometric portfolio analysis & international co-authorship network
#          modeling for Digital Agriculture & Sustainable Food Systems STI.
# Author: Dr. Ahmet Akın Atasoy
# ==============================================================================

library(tidyverse)
library(bibliometrix)
library(igraph)

# ------------------------------------------------------------------------------
# 1. Load Bibliographic Metadata (Scopus / OpenAlex / WoS BibTeX or CSV export)
# ------------------------------------------------------------------------------
# Note: Replace 'data/sti_agriculture_corpus.bib' with any exported Scopus/WoS/OpenAlex file
run_bibliometric_pipeline <- function(file_path, format_type = "bibtex") {
  
  # Convert raw bibliographic records into standard bibliometrix dataframe
  M <- convert2df(file = file_path, dbsource = "scopus", format = format_type)
  
  # Descriptive scientometric summary (Annual growth, top journals, H-index, citations)
  results <- biblioAnalysis(M, sep = ";")
  summary_stats <- summary(object = results, k = 15, pause = FALSE)
  
  # ----------------------------------------------------------------------------
  # 2. Country Scientific Collaboration Network (Co-Authorship Matrix)
  # ----------------------------------------------------------------------------
  M_country <- metaTagExtraction(M, Field = "AU_CO", sep = ";")
  NetMatrix <- biblioNetwork(
    M_country,
    analysis = "collaboration",
    network = "countries",
    sep = ";"
  )
  
  # Convert adjacency matrix to igraph object for topological metrics
  g <- graph_from_adjacency_matrix(NetMatrix, mode = "undirected", weighted = TRUE, diag = FALSE)
  
  network_metrics <- tibble(
    country = V(g)$name,
    degree_centrality = degree(g),
    betweenness_centrality = betweenness(g, normalized = TRUE),
    eigenvector_centrality = eigen_centrality(g)$vector
  ) %>%
    arrange(desc(betweenness_centrality))
  
  # ----------------------------------------------------------------------------
  # 3. Thematic Evolution & Keyword Co-Occurrence Mapping
  # ----------------------------------------------------------------------------
  thematic_map <- thematicMap(
    M,
    field = "ID",       # Keywords Plus / Author Keywords
    n = 250,
    minfreq = 3,
    stemming = FALSE,
    size = 0.5,
    n.labels = 3,
    repel = TRUE
  )
  
  return(list(
    summary = summary_stats,
    country_network_metrics = network_metrics,
    thematic_map = thematic_map
  ))
}

# Example execution block (runs when valid corpus file is present)
if (file.exists("data/sti_agriculture_corpus.bib")) {
  output <- run_bibliometric_pipeline("data/sti_agriculture_corpus.bib")
  print(head(output$country_network_metrics, 10))
} else {
  message("Pipeline initialized. Place a Scopus/WoS/OpenAlex BibTeX file in 'data/' to execute.")
}
