## Instance `lta69`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|10|508701|508701|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta69 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta69.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta69, lta69_makespan, lta69_makespan_is_optimal

machine_matrix, processing_times = lta69
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta69 = load_instance("lta69")

machine_matrix, processing_times = lta69
```

### Solution

The following solution has a makespan of 508701. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta69/lta69_solution.txt
:language: none
```

{download}`Download the solution of lta69 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta69/lta69_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

This solution is too large to be displayed here.

{download}`Download the solution of lta69 in DataFrame format (.py) <../../../../resources/jsp_instances_solutions/lta/lta69/lta69_solution.py>`

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta69")
```
