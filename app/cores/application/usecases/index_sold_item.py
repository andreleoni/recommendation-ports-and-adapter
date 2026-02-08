from typing import Optional
from ..deps import IndexSoldItemDeps
from ..dto import IndexSoldItemDto
from ...domain.services.feature_extractor import FeatureExtractor

class IndexSoldItemUseCase():
  deps: IndexSoldItemDeps

  def __init__(self, deps: IndexSoldItemDeps):
    self.deps = deps

  def execute(self, dto: IndexSoldItemDto):
    # get record on mongodb

    with self.deps.uow as uow:
      product = uow.products.get_by_id(IndexSoldItemDto.product_id)

      extractor = FeatureExtractor()
