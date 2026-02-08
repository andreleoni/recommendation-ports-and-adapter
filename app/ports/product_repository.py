from typing import Protocol, runtime_checkable
from ..cores.domain.models.product import Product

@runtime_checkable
class ProductRepository(Protocol):
  def get_by_id(self, id: str) -> Product: ...
