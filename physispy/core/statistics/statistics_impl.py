from __future__ import annotations

from physispy.core.config import Configuration
from physispy.log import Log


class StatisticsImpl:
    STATISTICS_CONFIGURATION = "statistics_configuration"
    STATISTICS_DATA_FILE = "statistics_data_file"
    SAMPLE_RATE = "sample_rate"

    def __init__(self, pop) -> None:
        stat_conf = Configuration.get_physis_home() + Configuration.get_property(self.STATISTICS_CONFIGURATION)
        data_file = Configuration.get_physis_home() + Configuration.get_property(self.STATISTICS_DATA_FILE)
        self.pop = pop
        try:
            conf = self._load_properties(stat_conf)
            self._process_settings(conf)
            self.bw = open(data_file, "w")
            self._print_header()
        except Exception as exc:
            Log.error(f"Couldn't instantiate statistics {exc}")

    def _load_properties(self, path: str):
        props = {}
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    continue
                key, value = line.split("=", 1)
                props[key.strip()] = value.strip()
        return props

    def _process_settings(self, conf):
        self.sample_rate = int(conf.get(self.SAMPLE_RATE, "1"))
        self.nf = conf.get("minimum_fitness") == "yes"
        self.xf = conf.get("maximum_fitness") == "yes"
        self.xfer = conf.get("maximum_fitness_ever_reached") == "yes"
        self.avgf = conf.get("average_fitness") == "yes"
        self.nm = conf.get("minimum_merit") == "yes"
        self.xm = conf.get("maximum_merit") == "yes"
        self.xmer = conf.get("maximum_merit_ever_reached") == "yes"
        self.avgm = conf.get("average_merit") == "yes"
        self.xa = conf.get("maximum_age") == "yes"
        self.xaer = conf.get("maximum_age_ever_reached") == "yes"
        self.avga = conf.get("average_age") == "yes"
        self.nfo = conf.get("number_of_fertile_organisms") == "yes"
        self.nlo = conf.get("number_of_living_organisms") == "yes"
        self.xgl = conf.get("maximum_genome_length") == "yes"
        self.xgler = conf.get("maximum_genome_length_ever_reached") == "yes"
        self.avggl = conf.get("average_genome_length") == "yes"
        self.xel = conf.get("maximum_effective_length") == "yes"
        self.xeler = conf.get("maximum_effective_length_ever_reached") == "yes"
        self.avgel = conf.get("average_effective_length") == "yes"

    def gather_information(self, update: int) -> None:
        if (update % self.sample_rate) == 0:
            try:
                parts = [str(update)]
                if self.nf:
                    parts.append(str(self.pop.get_min_fitness()))
                if self.xf:
                    parts.append(str(self.pop.get_max_fitness()))
                if self.xfer:
                    parts.append(str(self.pop.get_max_fitness_ever_reached()))
                if self.avgf:
                    parts.append(str(self.pop.get_average_fitness()))
                if self.nm:
                    parts.append(str(self.pop.get_min_merit()))
                if self.xm:
                    parts.append(str(self.pop.get_max_merit()))
                if self.xmer:
                    parts.append(str(self.pop.get_max_merit_ever_reached()))
                if self.avgm:
                    parts.append(str(self.pop.get_average_merit()))
                if self.xa:
                    parts.append(str(self.pop.get_max_age()))
                if self.xaer:
                    parts.append(str(self.pop.get_max_age_ever_reached()))
                if self.avga:
                    parts.append(str(self.pop.get_average_age()))
                if self.nfo:
                    parts.append(str(self.pop.get_number_of_fertile_organisms()))
                if self.nlo:
                    parts.append(str(self.pop.get_number_of_living_organisms()))
                if self.xgl:
                    parts.append(str(self.pop.get_max_genome_length()))
                if self.xgler:
                    parts.append(str(self.pop.get_max_genome_length_ever_reached()))
                if self.avggl:
                    parts.append(str(self.pop.get_average_genome_length()))
                if self.xel:
                    parts.append(str(self.pop.get_max_effective_length()))
                if self.xeler:
                    parts.append(str(self.pop.get_max_effective_length_ever_reached()))
                if self.avgel:
                    parts.append(str(self.pop.get_average_effective_length()))
                self.bw.write("\t".join(parts) + "\n")
                self.bw.flush()
            except Exception as exc:
                Log.error(f"Error while writing the statistical data.{exc}")

    def _print_header(self) -> None:
        parts = ["update"]
        if self.nf:
            parts.append("minimum_fitness")
        if self.xf:
            parts.append("maximum_fitness")
        if self.xfer:
            parts.append("maximum_fitness_ever_reached")
        if self.avgf:
            parts.append("average_fitness")
        if self.nm:
            parts.append("minimum_merit")
        if self.xm:
            parts.append("maximum_merit")
        if self.xmer:
            parts.append("maximum_merit_ever_reached")
        if self.avgm:
            parts.append("average_merit")
        if self.xa:
            parts.append("maximum_age")
        if self.xaer:
            parts.append("maximum_age_ever_reached")
        if self.avga:
            parts.append("average_age")
        if self.nfo:
            parts.append("number_of_fertile_organisms")
        if self.nlo:
            parts.append("number_of_living_organisms")
        if self.xgl:
            parts.append("maximum_genome_length")
        if self.xgler:
            parts.append("maximum_genome_length_ever_reached")
        if self.avggl:
            parts.append("average_genome_length")
        if self.xel:
            parts.append("maximum_effective_length")
        if self.xeler:
            parts.append("maximum_effective_length_ever_reached")
        if self.avgel:
            parts.append("average_effective_length")
        self.bw.write("\t".join(parts) + "\n")
        self.bw.flush()
