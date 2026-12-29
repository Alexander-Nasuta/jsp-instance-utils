## Instance `dmu45`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|20|15|3217|3266|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu45.txt
:language: none
```

{download}`Download dmu45 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu45.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu45.txt
:language: none
```

{download}`Download dmu45 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu45.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu45, dmu45_makespan, dmu45_makespan_is_optimal

machine_matrix, processing_times = dmu45
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu45 = load_instance("dmu45")

machine_matrix, processing_times = dmu45
```

### Solution

There is no solution for this instance in this project.
