## Instance `lta70`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|10|521360|521360|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta70 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta70.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta70, lta70_makespan, lta70_makespan_is_optimal

machine_matrix, processing_times = lta70
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta70 = load_instance("lta70")

machine_matrix, processing_times = lta70
```

### Solution

The following solution has a makespan of 521360. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta70/lta70_solution.txt
:language: none
```

{download}`Download the solution of lta70 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta70/lta70_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

This solution is too large to be displayed here.

{download}`Download the solution of lta70 in DataFrame format (.py) <../../../../resources/jsp_instances_solutions/lta/lta70/lta70_solution.py>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta70")
```
