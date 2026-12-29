## Instance `lta23`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|10|1000|508161|508161|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta23 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta23.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta23, lta23_makespan, lta23_makespan_is_optimal

machine_matrix, processing_times = lta23
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta23 = load_instance("lta23")

machine_matrix, processing_times = lta23
```

### Solution

The following solution has a makespan of 508161. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

This solution is too large to be displayed here.

{download}`Download the solution of lta23 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta23/lta23_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

This solution is too large to be displayed here.

{download}`Download the solution of lta23 in DataFrame format (.py) <../../../../resources/jsp_instances_solutions/lta/lta23/lta23_solution.py>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta23")
```
