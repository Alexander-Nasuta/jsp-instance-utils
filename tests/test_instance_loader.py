import json
import pathlib as pl
import subprocess
import sys

import numpy as np
import pytest

from jsp_instance_utils import instances
from jsp_instance_utils.instance_loader import available_instances, load_instance
from jsp_instance_utils.instance_parser import parse_jps_standard_specification

RESOURCES_PATH = pl.Path(__file__).parent.parent / "resources"
STANDARD_INSTANCES_PATH = RESOURCES_PATH / "jsp_instances" / "standard"

INSTANCES_WITH_RESOURCE_FILE = sorted(p.stem for p in STANDARD_INSTANCES_PATH.glob("*.txt"))

# details of the generated and the large instances (gen, ko, lta). Most of them have no .txt file in this project
DETAILS = {
    details["name"]: details
    for file in ["generated.json", "large.json"]
    for details in json.loads((RESOURCES_PATH / "jps_instance_details" / "scheduling_lab" / file).read_text())
}
# best known bounds of all instances except the generated ones
BOUNDS = json.loads((RESOURCES_PATH / "jps_instance_details" / "bounds.json").read_text())["bounds"]
# loading all of them takes too long, so only a sample with small and large instances of each family is tested
DETAILS_SAMPLE = [*sorted(DETAILS)[::50], "ko01", "ko24"]


def test_available_instances():
    assert available_instances() == sorted({*INSTANCES_WITH_RESOURCE_FILE, *DETAILS})


@pytest.mark.parametrize("name", INSTANCES_WITH_RESOURCE_FILE)
def test_load_instance_matches_resource_file(name):
    expected, _ = parse_jps_standard_specification(STANDARD_INSTANCES_PATH / f"{name}.txt")
    assert np.array_equal(load_instance(name), expected)

    # the instance and its details are also available in the instances package
    assert getattr(instances, name) is load_instance(name)
    assert getattr(instances, f"{name}_n_machines") == expected[0].max() + 1
    assert isinstance(getattr(instances, f"{name}_makespan"), int)
    assert isinstance(getattr(instances, f"{name}_makespan_is_optimal"), bool)


@pytest.mark.parametrize("name", DETAILS_SAMPLE)
def test_load_instance_matches_details(name):
    details = DETAILS[name]
    machine_order, processing_times = load_instance(name)
    n_machines = getattr(instances, f"{name}_n_machines")

    assert len(machine_order) == details["jobs"]
    assert n_machines == details["machines"]
    assert machine_order.max() < n_machines
    assert np.array_equal(machine_order == -1, processing_times == -1)
    if not name.startswith("ko"):  # every job visits every machine exactly once
        assert (np.sort(machine_order, axis=1) == np.arange(n_machines)).all()

    if name.startswith("gen"):  # the bounds of the other instances are tested below
        is_optimal = details["optimum"] is not None
        makespan = details["optimum"] if is_optimal else details["bounds"]["upper"]
        assert getattr(instances, f"{name}_makespan_is_optimal") is is_optimal
        assert getattr(instances, f"{name}_makespan") == makespan


def test_makespans_match_bounds():
    assert set(BOUNDS) == {name for name in available_instances() if not name.startswith("gen")}
    for name, bounds in BOUNDS.items():
        # read the end of the files, because loading all large instances takes too long
        family = name.rstrip("0123456789")
        lines = (pl.Path(instances.__path__[0]) / family / f"{name}.py").read_text().splitlines()[-2:]
        assert lines == [
            f"{name}_makespan = {bounds['upper_bound']}",
            f"{name}_makespan_is_optimal = {bounds['lower_bound'] == bounds['upper_bound']}",
        ]


def test_optimality_of_makespans():
    from jsp_instance_utils.instances import abz7_makespan_is_optimal, abz8_makespan, dmu80_makespan_is_optimal

    assert abz7_makespan_is_optimal is True
    assert abz8_makespan == 667
    assert dmu80_makespan_is_optimal is False


@pytest.mark.parametrize("name", ["ft07", "", "ft", "ft06_makespan", "../ft06"])
def test_load_unknown_instance(name):
    with pytest.raises(ValueError, match="unknown JSP instance"):
        load_instance(name)


def test_unknown_attribute():
    with pytest.raises(AttributeError):
        instances.ft07


def test_only_requested_instance_is_imported():
    code = (
        "import sys; from jsp_instance_utils.instances import ft06, ft06_makespan; assert ft06_makespan == 55; "
        "assert [m for m in sys.modules if m.startswith('jsp_instance_utils.instances.') and m.count('.') == 3] "
        "== ['jsp_instance_utils.instances.ft.ft06']"
    )
    subprocess.run([sys.executable, "-c", code], check=True)
