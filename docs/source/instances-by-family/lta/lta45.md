## Instance `lta45`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|100|100|61766|75852|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta45 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta45.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta45, lta45_makespan, lta45_makespan_is_optimal

machine_matrix, processing_times = lta45
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta45 = load_instance("lta45")

machine_matrix, processing_times = lta45
```

### Solution

The following solution has a makespan of 75852. Source: JSPLib, https://jsplib.org, submission XZC2026 (issue 35).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta45/lta45_solution.txt
:language: none
```

{download}`Download the solution of lta45 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta45/lta45_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

This solution is too large to be displayed here.

{download}`Download the solution of lta45 in DataFrame format (.py) <../../../../resources/jsp_instances_solutions/lta/lta45/lta45_solution.py>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta45")
```
