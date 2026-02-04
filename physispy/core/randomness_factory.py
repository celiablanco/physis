from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.randomness import JavaUtilRandom, MersenneTwister, Randomness
from physispy.log import Log


class RandomnessFactory:
    RANDOM_SEED = "random_seed"
    RANDOM_GENERATOR = "random_number_generator"

    @staticmethod
    def create_randomness() -> Randomness:
        seed_str = Configuration.get_property(RandomnessFactory.RANDOM_SEED)
        if seed_str is None or seed_str == "":
            seed = None
            Log.status("RANDOM SEED: timestamp")
        else:
            Log.status(f"RANDOM SEED: {seed_str}")
            seed = int(seed_str)
        rng_type = Configuration.get_property(RandomnessFactory.RANDOM_GENERATOR)
        if rng_type == "MersenneTwister":
            Log.status("Random Number Generator: Mersenne-Twister")
            return MersenneTwister(seed)
        if rng_type == "JavaUtilRandom":
            Log.status("Random Number Generator: JavaUtilRandom")
            return JavaUtilRandom(seed)
        Log.error("No valid random number generator given!")
        return JavaUtilRandom(seed)
