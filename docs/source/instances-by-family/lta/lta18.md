## Instance `lta18`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|10|100|56466|56466|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/lta18.txt
:language: none
```

{download}`Download lta18 in standard format (.txt) <../../../../resources/jsp_instances/standard/lta18.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/lta18.txt
:language: none
```

{download}`Download lta18 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/lta18.txt>`

### Python Import

```python
from jsp_instance_utils.instances import lta18, lta18_makespan, lta18_makespan_is_optimal

machine_matrix, processing_times = lta18
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta18 = load_instance("lta18")

machine_matrix, processing_times = lta18
```

### Solution

The following solution has a makespan of 56466. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta18/lta18_solution.txt
:language: none
```

{download}`Download the solution of lta18 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta18/lta18_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta18/lta18_solution.py
:language: python
```

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta18")
```
