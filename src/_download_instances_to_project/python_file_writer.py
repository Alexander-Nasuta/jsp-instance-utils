import json
import pathlib as pl
import re
import sys
from collections.abc import Callable

import numpy as np

from jsp_instance_utils.instance_parser import parse_jps_standard_specification, parse_jps_taillard_specification


def parse_instance_details(instance_details_file_path: pl.Path) -> dict:
    """
    reads 'jps_instance_details/benchmark_details.json' file and returns it as a dictionary.

    make sure to download the instance details beforehand (run 'download_benchmark_instances_details' once)

    :return: the 'jps_instance_details/benchmark_details.json'-file as a python dictionary
    """
    with open(instance_details_file_path) as f:
        details_dict = json.load(f)
    return details_dict


def instance_family(instance_name: str) -> str:
    """
    returns the family of an instance, which is the leading letters of its name (for example 'ft' for 'ft06').

    :param instance_name:   the name of the instance
    :return:                the name of the instance family
    """
    match = re.fullmatch(r"([a-z]+)\d+", instance_name)
    if match is None:
        raise ValueError(f"'{instance_name}' is not a valid instance name. Expected letters followed by digits.")
    return match.group(1)


def render_instance_file(instance_name: str, instance: np.ndarray, n_machines: int, makespan: int,
                         makespan_is_optimal: bool) -> str:
    """
    renders the content of the python file of a single instance.

    :param instance_name:       the name of the instance
    :param instance:            the instance as numpy array of shape (2, n_jobs, max_operations)
    :param n_machines:          the number of machines
    :param makespan:            the lowest known makespan
    :param makespan_is_optimal: whether the makespan is known to be optimal
    :return:                    the content of the python file
    """
    prefix = f"{instance_name} = np.array("
    array_str = np.array2string(instance, separator=', ', prefix=prefix, threshold=sys.maxsize, max_line_width=120)
    return (
        f"import numpy as np\n\n"
        f"{prefix}{array_str})\n\n"
        f"{instance_name}_n_machines = {n_machines}\n"
        f"{instance_name}_makespan = {makespan}\n"
        f"{instance_name}_makespan_is_optimal = {makespan_is_optimal}\n"
    )


def write_instance_file(instances_package_path: pl.Path, instance_name: str, instance: np.ndarray, n_machines: int,
                        makespan: int, makespan_is_optimal: bool) -> pl.Path:
    """
    writes an instance to '<instances package>/<family>/<instance name>.py'. The family package is created if needed.

    :param instances_package_path:  path of the package 'jsp_instance_utils.instances'
    :param instance_name:           the name of the instance
    :param instance:                the instance as numpy array of shape (2, n_jobs, max_operations)
    :param n_machines:              the number of machines
    :param makespan:                the lowest known makespan
    :param makespan_is_optimal:     whether the makespan is known to be optimal
    :return:                        the path of the written file
    """
    family = instance_family(instance_name)
    family_path = instances_package_path.joinpath(family)
    family_path.mkdir(parents=True, exist_ok=True)

    init_file = family_path.joinpath("__init__.py")
    if not init_file.exists():
        init_file.write_text(f'"""JSP instances of the \'{family}\' family. Each module contains one instance."""\n')

    instance_file = family_path.joinpath(f"{instance_name}.py")
    instance_file.write_text(render_instance_file(instance_name, instance, n_machines, makespan, makespan_is_optimal))
    return instance_file


def write_scheduling_lab_instances(instances_package_path: pl.Path, details_file_path: pl.Path,
                                   get_instance_path: Callable[[dict], pl.Path]) -> None:
    """
    writes all instances of an index file of https://github.com/SchedulingLab/jsp-instances (for example 'large.json').
    If the optimal makespan of an instance is not known, the upper bound is used as the lowest known makespan.

    :param instances_package_path:  path of the package 'jsp_instance_utils.instances'
    :param details_file_path:       path of the index file
    :param get_instance_path:       returns the path of the .txt file for an entry of the index file
    """
    with open(details_file_path) as f:
        all_details = json.load(f)
    for details in all_details:
        instance, _ = parse_jps_standard_specification(get_instance_path(details))
        is_optimal = details["optimum"] is not None
        write_instance_file(instances_package_path, details["name"], instance, n_machines=details["machines"],
                            makespan=details["optimum"] if is_optimal else details["bounds"]["upper"],
                            makespan_is_optimal=is_optimal)


def update_makespans(instances_package_path: pl.Path, bounds_file_path: pl.Path) -> None:
    """
    updates the makespans of the existing python files according to the bounds in 'bounds.json'. The makespan is optimal,
    if the lower bound is equal to the upper bound.

    :param instances_package_path:  path of the package 'jsp_instance_utils.instances'
    :param bounds_file_path:        path of 'bounds.json' (see bounds_downloader.py)
    """
    for name, bounds in json.loads(bounds_file_path.read_text())["bounds"].items():
        instance_file = instances_package_path.joinpath(instance_family(name)).joinpath(f"{name}.py")
        content, separator, _ = instance_file.read_text().rpartition(f"{name}_makespan = ")
        if not separator:
            raise ValueError(f"no makespan found in '{instance_file}'")
        instance_file.write_text(
            f"{content}{name}_makespan = {bounds['upper_bound']}\n"
            f"{name}_makespan_is_optimal = {bounds['lower_bound'] == bounds['upper_bound']}\n"
        )


if __name__ == '__main__':
    project_path = pl.Path(__file__).resolve().parent.parent.parent
    details_path = project_path.joinpath("resources").joinpath("jps_instance_details")
    jsp_instances_path = project_path.joinpath("resources").joinpath("jsp_instances")
    package_path = project_path.joinpath("src").joinpath("jsp_instance_utils").joinpath("instances")

    # instances from http://jobshop.jjvh.nl/
    for name, details in parse_instance_details(details_path.joinpath("benchmark_details.json")).items():
        instance_numpy, _ = parse_jps_taillard_specification(jsp_instances_path / "taillard" / f"{name}.txt")
        write_instance_file(package_path, name, instance_numpy, n_machines=details["machines"],
                            makespan=details["upper_bound"], makespan_is_optimal=details["lb_optimal"])

    # industry instances from https://github.com/SchedulingLab/jsp-instances
    scheduling_lab_details_path = details_path.joinpath("scheduling_lab")
    write_scheduling_lab_instances(package_path, scheduling_lab_details_path.joinpath("industry.json"),
                                   lambda details: jsp_instances_path / "standard" / f"{details['name']}.txt")

    # The .txt files of the generated and the large instances are not part of this project because of their size.
    # To write these instances, pass the path to a clone of https://github.com/SchedulingLab/jsp-instances
    if len(sys.argv) > 1:
        scheduling_lab_repo_path = pl.Path(sys.argv[1])
        for details_file in ["generated.json", "large.json"]:
            write_scheduling_lab_instances(package_path, scheduling_lab_details_path.joinpath(details_file),
                                           lambda details: scheduling_lab_repo_path / details["path"])

    # use the best known bounds for all instances except the generated ones
    update_makespans(package_path, details_path.joinpath("bounds.json"))
