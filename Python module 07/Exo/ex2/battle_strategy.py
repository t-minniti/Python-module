from abc import ABC, abstractmethod
from ex0.creature import Creature
from ex1.capabilities import HealCapability, TransformCapability


class BattleStrategy(ABC):

    @abstractmethod
    def act(self, creature: Creature) -> str:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __str__(self) -> str:
        return "normal"

    def act(self, creature: Creature) -> str:
        return creature.attack()

    def is_valid(self, creature: Creature) -> bool:
        return True


class AggressiveStrategy(BattleStrategy):
    def __str__(self) -> str:
        return "aggressive"

    def act(self, creature: Creature) -> str:
        return "\n".join([
            creature.transform(),  # type: ignore[attr-defined]
            creature.attack(),
            creature.revert(),  # type: ignore[attr-defined]
        ])

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):
    def __str__(self) -> str:
        return "defensive"

    def act(self, creature: Creature) -> str:
        return "\n".join([
            creature.attack(),
            creature.heal(),  # type: ignore[attr-defined]
        ])

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
