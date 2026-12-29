## Instance `lta14`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|10|100|54889|54889|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/lta14.txt
:language: none
```

{download}`Download lta14 in standard format (.txt) <../../../../resources/jsp_instances/standard/lta14.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/lta14.txt
:language: none
```

{download}`Download lta14 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/lta14.txt>`

### Python Import

```python
from jsp_instance_utils.instances import lta14, lta14_makespan, lta14_makespan_is_optimal

machine_matrix, processing_times = lta14
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta14 = load_instance("lta14")

machine_matrix, processing_times = lta14
```

### Solution

The following solution has a makespan of 54889. Source: computed with OR-Tools (CP-SAT).

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta14/lta14_solution.txt
:language: none
```

{download}`Download the solution of lta14 in text format (.txt) <../../../../resources/jsp_instances_solutions/lta/lta14/lta14_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

```{literalinclude} ../../../../resources/jsp_instances_solutions/lta/lta14/lta14_solution.py
:language: python
```

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("lta14")
```
