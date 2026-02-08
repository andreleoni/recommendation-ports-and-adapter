from dataclasses import dataclass

@dataclass(frozen=True)
class IndexSoldItemDto():
  product_id: str