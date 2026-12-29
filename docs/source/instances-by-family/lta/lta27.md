## Instance `lta27`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|10|1000|514921|514921|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta27 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta27.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta27, lta27_makespan, lta27_makespan_is_optimal

machine_matrix, processing_times = lta27
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta27 = load_instance("lta27")

machine_matrix, processing_times = lta27
```

### Solution

The following solution has a makespan of 514921. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

This solution is too large to be displayed here.

{download}`Download the solution of lta27 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta27/lta27_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

This solution is too large to be displayed here.

{download}`Download the solution of lta27 in DataFrame format (.py) <../../../../resources/jsp_instances_solutions/lta/lta27/lta27_solution.py>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta27")
```
