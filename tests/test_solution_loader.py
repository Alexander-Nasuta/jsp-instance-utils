import json
import pathlib as pl

import numpy as np
import pytest

from jsp_instance_utils import instances
from jsp_instance_utils.instance_loader import available_instances, load_instance
from jsp_instance_utils.solution_loader import available_solutions, evaluate_solution, load_solution, solution_source

BOUNDS_PATH = pl.Path(__file__).parent.parent / "resources" / "jps_instance_details" / "bounds.json"
BOUNDS = json.loads(BOUNDS_PATH.read_text())["bounds"]


def test_available_solutions():
    assert {"ft06", "la01", "mt00", "lta01"} <= set(available_solutions()) <= set(available_instances())


@pytest.mark.parametrize("name", available_solutions())
def test_solution_is_valid_and_has_best_known_makespan(name):
    makespan = evaluate_solution(load_instance(name), load_solution(name))
    assert makespan == BOUNDS[name]["upper_bound"] == getattr(instances, f"{name}_makespan")
    assert solution_source(name)


@pytest.mark.parametrize("name", available_solutions())
def test_padding_of_solution_matches_instance(name):
    assert np.array_equal(load_solution(name) == -1, load_instance(name)[0] == -1)


def test_unknown_names():
    with pytest.raises(ValueError, match="unknown JSP instance 'ft07'"):
        load_solution("ft07")
    with pytest.raises(ValueError, match="there is no solution for JSP instance 'gen0001'"):
        load_solution("gen0001")


def test_evaluate_solution_rejects_invalid_solutions():
    ft06 = load_instance("ft06")
    solution = load_solution("ft06")

    with pytest.raises(ValueError, match="expected start times of shape"):
        evaluate_solution(ft06, solution[:-1])
    with pytest.raises(ValueError, match="must not be negative"):
        evaluate_solution(ft06, np.full_like(solution, -1))
    with pytest.raises(ValueError, match="before the previous operation is finished"):
        evaluate_solution(ft06, np.zeros_like(solution))

    # both jobs respect their order of operations, but use machine 0 at the same time
    instance = np.array([[[0, 1], [0, 1]], [[2, 1], [2, 1]]])
    with pytest.raises(ValueError, match="machine 0 processes two operations"):
        evaluate_solution(instance, np.array([[0, 2], [1, 3]]))
    assert evaluate_solution(instance, np.array([[0, 2], [2, 4]])) == 5


def test_evaluate_solution_with_padding():
    instance = np.array([[[0, 1], [1, -1]], [[2, 3], [1, -1]]])
    assert evaluate_solution(instance, np.array([[0, 2], [0, -1]])) == 5
