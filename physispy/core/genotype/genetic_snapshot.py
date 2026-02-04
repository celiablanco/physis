from __future__ import annotations

from physispy.core.genotype.gene_bank import GeneBank
from physispy.log import Log


class GeneticSnapshot:
    class Data:
        def __init__(self, org) -> None:
            self.number_of_occurrence = 1
            self.an_org = org

    def __init__(self, orgs) -> None:
        self.orgs = orgs
        self.snapshot = {}
        self.dominant_fitness = 0.0
        self.dominant_org = None

    def take_a_snapshot(self) -> None:
        self.snapshot.clear()
        if GeneBank.is_empty():
            Log.error("Genebank is empty. Genetic snapshot cannot be taken!")
            return
        self.orgs.reset()
        while self.orgs.has_next():
            org = self.orgs.next()
            if org.is_fertile():
                g = org.get_genome()
                name = GeneBank.get_genome_name(g)
                if name is None:
                    continue
                d = self.snapshot.get(name)
                if d is None:
                    self.snapshot[name] = self.Data(org)
                else:
                    d.number_of_occurrence += 1
                    if d.an_org.get_fitness() < org.get_fitness():
                        d.an_org = org
        self._search_for_dominant()

    def get_snapshot_size(self) -> int:
        return len(self.snapshot)

    def get_dominant_genotype(self):
        return self.dominant_org.get_genome()

    def get_dominant_fitness(self) -> float:
        return self.dominant_fitness

    def get_abundance(self, genotype_name: str) -> int:
        d = self.snapshot.get(genotype_name)
        if d is None:
            return 0
        return d.number_of_occurrence

    def _search_for_dominant(self) -> None:
        if not self.snapshot:
            Log.status("No genetic information. It's too early or life vanished.")
            return
        max_val = 0
        dom = None
        for d in self.snapshot.values():
            if max_val < d.number_of_occurrence:
                dom = d
                max_val = d.number_of_occurrence
        self.dominant_fitness = dom.an_org.get_fitness()
        self.dominant_org = dom.an_org
