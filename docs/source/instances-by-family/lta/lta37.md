## Instance `lta37`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|100|10|54051|54051|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/lta37.txt
:language: none
```

{download}`Download lta37 in standard format (.txt) <../../../../resources/jsp_instances/standard/lta37.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/lta37.txt
:language: none
```

{download}`Download lta37 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/lta37.txt>`

### Python Import

```python
from jsp_instance_utils.instances import lta37, lta37_makespan, lta37_makespan_is_optimal

machine_matrix, processing_times = lta37
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta37 = load_instance("lta37")

machine_matrix, processing_times = lta37
```

### Solution

The following solution has a makespan of 54051. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta37/lta37_solution.txt
:language: none
```

{download}`Download the solution of lta37 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta37/lta37_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta37/lta37_solution.py
:language: python
```

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta37")
```
