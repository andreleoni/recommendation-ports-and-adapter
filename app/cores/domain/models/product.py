from dataclasses import dataclass

@dataclass(slots=True)
class Product():
  id: str
  category: str