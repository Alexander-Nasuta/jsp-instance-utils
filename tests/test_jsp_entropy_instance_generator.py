import numpy as np
import pytest

from jsp_instance_utils.jsp_entropy_instance_generator import (
    generate_inter_instance_job_entropy_instances,
    generate_inter_instance_operation_entropy_instances,
    generate_intra_instance_operation_entropy_instances,
    inter_instance_job_entropy,
    inter_instance_operation_entropy,
    intra_instance_operation_entropy,
)
from jsp_instance_utils.jsp_or_tools_solver import solve_jsp

GENERATORS = [
    generate_intra_instance_operation_entropy_instances,
    generate_inter_instance_operation_entropy_instances,
    generate_inter_instance_job_entropy_instances,
]
ENTROPIES = [0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1]


def assert_valid(instances, shape, max_processing_time):
    assert instances.shape == shape
    n_machines = shape[-1]
    assert instances[:, 0].min() >= 0 and instances[:, 0].max() < n_machines
    assert instances[:, 1].min() >= 1 and instances[:, 1].max() <= max_processing_time


def test_entropy_measures():
    identical_operations = np.array([[[0, 0], [0, 0]], [[5, 5], [5, 5]]])
    identical_jobs = np.array([[[0, 1], [0, 1]], [[5, 5], [5, 5]]])
    unique_operations = np.array([[[0, 1], [0, 1]], [[1, 2], [3, 4]]])

    assert intra_instance_operation_entropy(identical_operations) == 0
    assert intra_instance_operation_entropy(identical_jobs) == pytest.approx(0.5)  # two operations, two times each
    assert intra_instance_operation_entropy(unique_operations) == pytest.approx(1)

    assert inter_instance_operation_entropy([identical_operations] * 3) == 0
    assert inter_instance_operation_entropy([unique_operations] * 2) == pytest.approx(np.log(4) / np.log(8))
    assert inter_instance_job_entropy([identical_jobs] * 3) == 0
    assert inter_instance_job_entropy([unique_operations]) == pytest.approx(1)


def test_job_entropy_depends_on_operation_sequence():
    assert inter_instance_job_entropy([np.array([[[0, 1], [1, 0]], [[5, 6], [6, 5]]])]) == pytest.approx(1)


def test_entropy_ignores_padding():
    padded = np.array([[[0, 0], [0, -1]], [[5, 5], [5, -1]]])
    assert intra_instance_operation_entropy(padded) == 0


# the number of jobs and machines are different to make sure that they are not mixed up
@pytest.mark.parametrize("entropy", ENTROPIES)
def test_intra_instance_operation_entropy(entropy):
    instances = generate_intra_instance_operation_entropy_instances(5, 8, 6, entropy, seed=0)
    assert_valid(instances, (5, 2, 8, 6), max_processing_time=30)
    for instance in instances:
        assert intra_instance_operation_entropy(instance) == pytest.approx(entropy, abs=0.02)


@pytest.mark.parametrize("entropy", ENTROPIES)
def test_inter_instance_operation_entropy(entropy):
    instances = generate_inter_instance_operation_entropy_instances(10, 8, 6, entropy, max_processing_time=80, seed=0)
    assert_valid(instances, (10, 2, 8, 6), max_processing_time=80)
    assert inter_instance_operation_entropy(instances) == pytest.approx(entropy, abs=0.02)


@pytest.mark.parametrize("entropy", ENTROPIES)
def test_inter_instance_job_entropy(entropy):
    instances = generate_inter_instance_job_entropy_instances(20, 8, 6, entropy, seed=0)
    assert_valid(instances, (20, 2, 8, 6), max_processing_time=9)
    assert inter_instance_job_entropy(instances) == pytest.approx(entropy, abs=0.02)


@pytest.mark.parametrize("generate", GENERATORS)
def test_seed(generate):
    arguments = dict(n_instances=4, n_jobs=6, n_machines=5, entropy=0.5, max_processing_time=30)
    assert np.array_equal(generate(**arguments, seed=1), generate(**arguments, seed=1))
    assert not np.array_equal(generate(**arguments, seed=1), generate(**arguments, seed=2))


@pytest.mark.parametrize("generate", GENERATORS)
def test_invalid_parameters(generate):
    arguments = dict(n_instances=4, n_jobs=6, n_machines=5, entropy=0.5, max_processing_time=30)
    for invalid in [{"entropy": -0.1}, {"entropy": 1.1}, {"n_instances": 0}, {"n_jobs": 0}, {"n_machines": 0},
                    {"max_processing_time": 0}]:
        with pytest.raises(ValueError, match=next(iter(invalid))):
            generate(**{**arguments, **invalid})


def test_max_processing_time_too_small():
    with pytest.raises(ValueError, match="max_processing_time of at least 6"):
        generate_intra_instance_operation_entropy_instances(1, 6, 6, entropy=1, max_processing_time=5)
    with pytest.raises(ValueError, match="max_processing_time"):
        generate_inter_instance_job_entropy_instances(1, 3, 1, entropy=1, max_processing_time=2)


def test_unreachable_entropy():
    # a pool of 4 operations has only a few possible entropies
    with pytest.raises(RuntimeError, match="could not find a distribution"):
        generate_intra_instance_operation_entropy_instances(1, 2, 2, entropy=0.1, max_attempts=3, seed=0)


def test_instances_can_be_solved():
    for instance in generate_intra_instance_operation_entropy_instances(2, 6, 6, entropy=0.5, seed=0):
        machines, processing_times = instance
        makespan, status, *_ = solve_jsp(instance, plot_results=False, time_limit=20, num_workers=4)
        assert status in ("OPTIMAL", "FEASIBLE")
        assert makespan >= processing_times.sum(axis=1).max()
        assert makespan >= np.bincount(machines.ravel(), weights=processing_times.ravel()).max()
