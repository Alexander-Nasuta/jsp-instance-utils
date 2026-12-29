## Instance `lta63`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|10|517493|517493|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta63 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta63.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta63, lta63_makespan, lta63_makespan_is_optimal

machine_matrix, processing_times = lta63
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta63 = load_instance("lta63")

machine_matrix, processing_times = lta63
```

### Solution

The following solution has a makespan of 517493. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta63/lta63_solution.txt
:language: none
```

{download}`Download the solution of lta63 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta63/lta63_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

This solution is too large to be displayed here.

{download}`Download the solution of lta63 in DataFrame format (.py) <../../../../resources/jsp_instances_solutions/lta/lta63/lta63_solution.py>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta63")
```
