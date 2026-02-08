app/
  main.py                        # FastAPI / CLI entrypoints

  core/
    domain/
      models/
        product.py               # ProductDoc, QueryPayload, Features, Candidate, Result
        track.py                 # Track enum + TrackPolicy dataclass
      services/
        feature_extractor.py     # transforma payload em Features (domínio + regras)
        track_router.py          # decide trilha A/B/C (puro)
        score_combiner.py        # RRF + normalização (puro)
        filter_policy.py         # filtros iniciais + relaxamento por trilha (puro)
        rerank_policy.py         # trilha-aware reranking (puro)
        validators.py            # kill-switches por trilha (puro)
        explanation_builder.py   # “por que rankeou assim?” (puro)
      errors.py
      constants.py

    application/
      usecases/
        search_similar_products.py  # único fluxo online
        index_sold_items.py         # pipeline offline/async
      dto.py                        # Request/Response DTOs (se quiser separar)

  ports/
    llm.py
    embeddings.py
    search_index.py
    repository.py
    metrics.py
    clock.py

  adapters/
    llm/
      gemini_flash.py
    embeddings/
      marqo_clip.py
      sentence_transformers.py
    search/
      elasticsearch.py
    repository/
      mongodb.py
    metrics/
      prometheus.py
      logging.py

  config/
    settings.py                  # pydantic settings
    sku_attributes.yml
    rerank_config.yml

  tests/
    unit/
      domain/
        test_track_router.py
        test_filter_policy.py
        test_rerank_policy.py
        test_validators.py
        test_rrf.py
    property/
      test_properties.py
    integration/
      test_search_e2e.py
      test_indexing_e2e.py# ports-and-adapters-retrieval-python-example
# recommendation-ports-and-adapter
