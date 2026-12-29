## Instance `abz7`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|20|15|656|656|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/abz7.txt
:language: none
```

{download}`Download abz7 in standard format (.txt) <../../../../resources/jsp_instances/standard/abz7.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/abz7.txt
:language: none
```

{download}`Download abz7 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/abz7.txt>`

### Python Import

```python
from jsp_instance_utils.instances import abz7, abz7_makespan, abz7_makespan_is_optimal

machine_matrix, processing_times = abz7
```

```python
from jsp_instance_utils.instance_loader import load_instance

abz7 = load_instance("abz7")

machine_matrix, processing_times = abz7
```

### Solution

There is no solution for this instance in this project.
