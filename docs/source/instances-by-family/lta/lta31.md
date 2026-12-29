## Instance `lta31`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|100|10|54951|54951|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/lta31.txt
:language: none
```

{download}`Download lta31 in standard format (.txt) <../../../../resources/jsp_instances/standard/lta31.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/lta31.txt
:language: none
```

{download}`Download lta31 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/lta31.txt>`

### Python Import

```python
from jsp_instance_utils.instances import lta31, lta31_makespan, lta31_makespan_is_optimal

machine_matrix, processing_times = lta31
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta31 = load_instance("lta31")

machine_matrix, processing_times = lta31
```

### Solution

The following solution has a makespan of 54951. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta31/lta31_solution.txt
:language: none
```

{download}`Download the solution of lta31 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta31/lta31_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta31/lta31_solution.py
:language: python
```

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta31")
```
