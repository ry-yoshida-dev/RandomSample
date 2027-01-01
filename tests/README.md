# tests

## Overview

Pytest suite covering seeded deterministic behaviour, statistical sanity checks, and error handling.

## Components

| Component | Responsibility |
| --- | --- |
| [test_sampler.py](test_sampler.py) | Every sampler honours the shared `Sampler` contract. |
| [test_random_generator.py](test_random_generator.py) | The open unit interval and the result type. |
| [test_sample_size.py](test_sample_size.py) | Count / fraction resolution and validation. |
| [test_array_sampler.py](test_array_sampler.py) | Uniform and weighted array sampling. |
| [test_reservoir.py](test_reservoir.py) | Algorithm L reservoir and its sampler. |
| [test_weighted_reservoir.py](test_weighted_reservoir.py) | Weighted reservoir and its sampler. |
| [test_bernoulli_sampler.py](test_bernoulli_sampler.py) | Rate-based sampling, eager and lazy. |
| [test_stratum_allocator.py](test_stratum_allocator.py) | Allocation rounding, capping, and minimums. |
| [test_stratified_sampler.py](test_stratified_sampler.py) | Stratified and quota sampling. |
| [test_batch_index_sampler.py](test_batch_index_sampler.py) | Batched NumPy index sampling, every strategy. |
