## Instance `lta57`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|100|1000|522537|524619|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta57 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta57.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta57, lta57_makespan, lta57_makespan_is_optimal

machine_matrix, processing_times = lta57
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta57 = load_instance("lta57")

machine_matrix, processing_times = lta57
```

### Solution

The following solution has a makespan of 524619. Source: JSPLib, https://jsplib.org, submission DOFP2026 (issue 54).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

This solution is too large to be displayed here.

{download}`Download the solution of lta57 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta57/lta57_solution.txt>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta57")
```
