from __future__ import annotations

from dataclasses import dataclass


@dataclass
class BiologicalEvent:
    organism: "DigitalOrganism"


@dataclass
class ProliferationEvent(BiologicalEvent):
    new_seed: "GeneticCodeTape"

    def refill(self, newseed, digorg) -> None:
        self.new_seed = newseed
        self.organism = digorg


@dataclass
class InteractionEvent(BiologicalEvent):
    def refill(self, digorg) -> None:
        self.organism = digorg

    def get_metabolism(self):
        return self.organism.get_metabolism()

    def get_performed_tasks(self):
        return self.organism.get_performed_tasks()


class InteractionEventListener:
    def interaction_occured(self, interaction_event: InteractionEvent) -> None:
        raise NotImplementedError


class ProliferationEventListener:
    def proliferation_performed(self, prolevent: ProliferationEvent) -> None:
        raise NotImplementedError
