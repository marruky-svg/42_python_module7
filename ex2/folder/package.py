from abc import ABC, abstractmethod


class BattleStrategy(ABC):
	@abstractmethod
	def act(self) -> str:
		...

	@abstractmethod
	def is_valid(self) -> bool:
		...

