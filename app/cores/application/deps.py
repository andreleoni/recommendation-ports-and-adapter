from dataclasses import dataclass
from ...ports.uow import UnitOfWork

@dataclass(frozen=True)
class IndexSoldItemDeps():
  uow: UnitOfWork
