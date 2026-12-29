import datetime
import json
import logging
import pathlib as pl
import re

import requests

log = logging.getLogger(__name__)

# includes the upper bounds of validated submissions that are not in bks.json yet
JSPLIB_BOUNDS_URL = "https://raw.githubusercontent.com/ScheduleOpt/benchmarks/main/jobshop/solutions/bks_pending.json"


def jsplib_name(instance_name: str, origin: str | None = None) -> str:
    """
    returns the name of an instance in JSPLib (https://jsplib.org).

    :param instance_name:   the name of the instance in this project
    :param origin:          the original name of the instance, only needed for the 'ko' and 'lta' instances
    :return:                the name of the instance in JSPLib
    """
    family, number = re.fullmatch(r"([a-z]+)(\d+)", instance_name).groups()
    if family == "ta":
        return f"{instance_name}js"
    if family == "yn":
        return f"yn{int(number)}"
    if family == "mt":
        return f"bel{number}"
    if family == "lta":  # for example 'tai_j10_m100_1'
        return "tai_{}_{}_{}".format(*re.fullmatch(r"tai_j(\d+)_m(\d+)_(\d+)", origin).groups())
    if family == "ko":  # for example 'short-js-600000-100-10000-1'
        return "dct-{}-{}-{}-{}".format(*re.fullmatch(r"(short|long)-js-600000-(\d+)-(\d+)-(\d+)", origin).groups())
    return instance_name


def download_bounds(details_path: pl.Path) -> None:
    """
    downloads the best known bounds of all instances except the generated ones ('gen') from JSPLib and saves them as
    'bounds.json'.

    :param details_path:    path of the directory 'jps_instance_details'
    """
    origins = {name: None for name in json.loads(details_path.joinpath("benchmark_details.json").read_text())}
    for file in ["industry.json", "large.json"]:
        for details in json.loads(details_path.joinpath("scheduling_lab").joinpath(file).read_text()):
            origins[details["name"]] = details.get("origin")

    log.info(f"downloading bounds from {JSPLIB_BOUNDS_URL}")
    response = requests.get(JSPLIB_BOUNDS_URL, timeout=60)
    response.raise_for_status()
    jsplib = {entry["instance"]: entry for entry in response.json()}

    bounds = {}
    for name, origin in sorted(origins.items()):
        entry = jsplib[jsplib_name(name, origin)]
        lower_bound, upper_bound = entry["lower_bound"], entry["upper_bound"]
        if lower_bound > upper_bound:
            raise ValueError(f"invalid bounds for instance '{name}': [{lower_bound}, {upper_bound}]")
        bounds[name] = {"lower_bound": lower_bound, "upper_bound": upper_bound}

    details_path.joinpath("bounds.json").write_text(json.dumps({
        "source": "JSPLib by Diego Olivier Fernandez Pons, https://jsplib.org",
        "url": JSPLIB_BOUNDS_URL,
        "retrieved": datetime.date.today().isoformat(),
        "bounds": bounds,
    }, indent=4) + "\n")


if __name__ == '__main__':
    # run python_file_writer.py and docs/generate_instance_pages.py afterwards to update the package and the documentation
    download_bounds(pl.Path(__file__).resolve().parent.parent.parent / "resources" / "jps_instance_details")
