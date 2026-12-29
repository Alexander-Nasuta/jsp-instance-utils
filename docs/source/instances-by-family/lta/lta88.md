## Instance `lta88`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|1000|549220|763555|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta88 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta88.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta88, lta88_makespan, lta88_makespan_is_optimal

machine_matrix, processing_times = lta88
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta88 = load_instance("lta88")

machine_matrix, processing_times = lta88
```

### Solution

The following solution has a makespan of 763555. Source: JSPLib, https://jsplib.org, submission DOFP2026 (issue 52).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

This solution is too large to be displayed here.

[Download the solution of lta88 in text format (.txt)](https://github.com/Alexander-Nasuta/jsp-instance-utils/raw/main/resources/jsp_instances_solutions/lta/lta88/lta88_solution.txt)
