## Instance `abz9`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|20|15|678|678|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/abz9.txt
:language: none
```

{download}`Download abz9 in standard format (.txt) <../../../../resources/jsp_instances/standard/abz9.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/abz9.txt
:language: none
```

{download}`Download abz9 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/abz9.txt>`

### Python Import

```python
from jsp_instance_utils.instances import abz9, abz9_makespan, abz9_makespan_is_optimal

machine_matrix, processing_times = abz9
```

```python
from jsp_instance_utils.instance_loader import load_instance

abz9 = load_instance("abz9")

machine_matrix, processing_times = abz9
```

### Solution

There is no solution for this instance in this project.
