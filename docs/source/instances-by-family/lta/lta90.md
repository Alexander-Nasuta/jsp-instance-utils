## Instance `lta90`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|1000|549075|761671|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta90 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta90.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta90, lta90_makespan, lta90_makespan_is_optimal

machine_matrix, processing_times = lta90
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta90 = load_instance("lta90")

machine_matrix, processing_times = lta90
```

### Solution

The following solution has a makespan of 761671. Source: JSPLib, https://jsplib.org, submission DOFP2026 (issue 52).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

This solution is too large to be displayed here.

[Download the solution of lta90 in text format (.txt)](https://github.com/Alexander-Nasuta/jsp-instance-utils/raw/main/resources/jsp_instances_solutions/lta/lta90/lta90_solution.txt)
