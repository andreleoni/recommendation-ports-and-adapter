from dataclasses import dataclass
from ..models import Product
from enum import Enum
from typing import Dict, List

class Category(str, Enum):
    DEFAULT = "default"
    MOCAS = "mocas"
    MOCAS_ROUPAS_ACESSORIOS = "mocas-roupas-acessorios"

    def __str__(self) -> str:
      return self.value


class CategoryAttributesSource(str, Enum):
  SYSTEM = "system"
  LLM = "llm"


@dataclass(kw_only=True)
class CategoryAttributes:
  name: str
  instructions: str
  source: CategoryAttributesSource



ATTRIBUTES_MAPPING: Dict[Category, List[CategoryAttributes]] = {
  Category.DEFAULT: [
    CategoryAttributes(
      name="condicao",
      instructions="Procure o tipo na imagem ou no texto",
      source=CategoryAttributesSource.LLM,
    ),
  ],
  Category.MOCAS: [
    CategoryAttributes(
      name="tipo",
      instructions="Procure o tipo na imagem ou no texto",
      source=CategoryAttributesSource.LLM,
    ),
    CategoryAttributes(
      name="marca",
      instructions="Procure a marca na imagem ou no texto",
      source=CategoryAttributesSource.LLM,
    ),
  ],
  Category.MOCAS_ROUPAS_ACESSORIOS: [
    CategoryAttributes(
      name="tipo",
      instructions="Procure o tipo na imagem ou no texto",
      source=CategoryAttributesSource.LLM,
    ),
    CategoryAttributes(
      name="marca",
      instructions="Procure a marca na imagem ou no texto",
      source=CategoryAttributesSource.LLM,
    ),
    CategoryAttributes(
      name="tecido",
      instructions="Procure a marca na imagem ou no texto",
      source=CategoryAttributesSource.LLM,
    ),
  ]
}

class FeatureExtractor:
  product: Product

  def __init__(self, product: Product):
    self.product = product

  def attributes(self) -> List[CategoryAttributes]:
    return ATTRIBUTES_MAPPING[self.find_best_category()]

  def find_best_category(self) -> Category:
    best_category = Category.DEFAULT
    best_category_len = 0

    for category in ATTRIBUTES_MAPPING:
      current_len = self.prefix_match_len(str(category), self.product.category)
      if best_category_len < current_len:
        best_category = category

    return best_category

  def prefix_match_len(self, a: str, b: str) -> int:
    count = 0
    for x, y in zip(a, b):
       if x != y:
          break
       count += 1
    return count



#### RUN WITH
# python -m app.cores.domain.services.feature_extractor
if __name__ == "__main__":
    # teste manual rápido
    product = Product(
        id="123",
        category="mocas",
    )

    extractor = FeatureExtractor(product)
    attrs = extractor.attributes()

    for attr in attrs:
        print(f"- {attr.name}: {attr.instructions} ({attr.source})")


    product = Product(
        id="123",
        category="aopskdopaksd",
    )

    extractor = FeatureExtractor(product)
    attrs = extractor.attributes()

    for attr in attrs:
        print(f"- {attr.name}: {attr.instructions} ({attr.source})")

    product = Product(
        id="123",
        category="mocas-roupas",
    )

    extractor = FeatureExtractor(product)
    attrs = extractor.attributes()

    for attr in attrs:
        print(f"- {attr.name}: {attr.instructions} ({attr.source})")