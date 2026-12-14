from abc import ABC, abstractmethod
from ex0.creature import Creature
from ex1.folder.package import TransformCapability, HealCapability


class BattleStrategyException(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        ...

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            name = "aggressive"
            i = f"Invalid Creature '{creature.name}' "
            txt = i  + f"for this {name} strategy"
            raise BattleStrategyException(txt)
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        creature_name = creature.__class__.__name__
        if not isinstance(creature, HealCapability):
            name = "defensive"
            i = f"Invalid Creature '{creature_name}' "
            txt = i  + f"for this {name} strategy"
            raise BattleStrategyException(txt)
        print(creature.attack())
        print(creature.heal())
