import numpy as np
import pytest

from jsp_instance_utils.jsp_or_tools_solver import solve_jsp


def test_ft06_instance():
    from jsp_instance_utils.instances import ft06

    makespan, status, *_ = solve_jsp(jsp_instance=ft06)

    assert status == "OPTIMAL"
    assert makespan == 55


@pytest.mark.parametrize("plot_results", [True, False])
def test_padded_instance(plot_results):
    # job 0 visits machine 0 twice, job 1 has one operation, job 2 has none
    instance = np.array([
        [[0, 1, 0], [1, -1, -1], [-1, -1, -1]],
        [[3, 2, 4], [5, -1, -1], [-1, -1, -1]],
    ])

    makespan, status, df, _ = solve_jsp(jsp_instance=instance, plot_results=plot_results)

    # either job 0 waits for job 1 on machine 1 (5 + 2 + 4) or the other way around (3 + 2 + 5 = 10 on machine 1)
    assert status == "OPTIMAL"
    assert makespan == 10
    assert len(df) == 4  # padding is not scheduled
    assert set(df["Resource"]) == {"Machine 0", "Machine 1"}


def test_inconsistent_padding():
    instance = np.array([[[0, 1], [1, -1]], [[3, 2], [5, 4]]])
    with pytest.raises(ValueError, match="Padding"):
        solve_jsp(jsp_instance=instance, plot_results=False)


def test_limits_are_passed_to_solver(monkeypatch):
    from ortools.sat.python import cp_model
    from jsp_instance_utils.instances import ft06

    solvers = []
    original_solve = cp_model.CpSolver.Solve

    def spy(self, *args, **kwargs):
        solvers.append(self)
        return original_solve(self, *args, **kwargs)

    monkeypatch.setattr(cp_model.CpSolver, "Solve", spy)
    makespan, status, *_ = solve_jsp(ft06, plot_results=False, time_limit=30, num_workers=2)

    assert (makespan, status) == (55, "OPTIMAL")
    assert solvers[0].parameters.max_time_in_seconds == 30
    assert solvers[0].parameters.num_workers == 2


def test_time_limit_returns_best_solution():
    from jsp_instance_utils.instances import dmu80, dmu80_makespan  # open instance, cannot be solved in 2 seconds

    makespan, status, _, info = solve_jsp(dmu80, plot_results=False, time_limit=2, num_workers=2)

    assert status == "FEASIBLE"
    assert makespan >= dmu80_makespan * 0.9
    assert info["solving_duration"] < 30


def test_time_limit_without_solution():
    from jsp_instance_utils.instances import dmu80

    with pytest.raises(RuntimeError, match="time limit"):
        solve_jsp(dmu80, plot_results=False, time_limit=1e-6, num_workers=1)


@pytest.mark.parametrize("limits", [{"time_limit": 0}, {"time_limit": -1}, {"num_workers": 0}])
def test_invalid_limits(limits):
    with pytest.raises(ValueError, match=next(iter(limits))):
        solve_jsp(np.array([[[0]], [[1]]]), plot_results=False, **limits)
