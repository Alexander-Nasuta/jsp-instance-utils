## Instance `lta83`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|1000|552580|763849|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta83 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta83.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta83, lta83_makespan, lta83_makespan_is_optimal

machine_matrix, processing_times = lta83
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta83 = load_instance("lta83")

machine_matrix, processing_times = lta83
```

### Solution

The following solution has a makespan of 763849. Source: JSPLib, https://jsplib.org, submission DOFP2026 (issue 52).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

This solution is too large to be displayed here.

[Download the solution of lta83 in text format (.txt)](https://github.com/Alexander-Nasuta/jsp-instance-utils/raw/main/resources/jsp_instances_solutions/lta/lta83/lta83_solution.txt)
