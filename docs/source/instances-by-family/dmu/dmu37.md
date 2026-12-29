## Instance `dmu37`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|50|20|5851|5851|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu37.txt
:language: none
```

{download}`Download dmu37 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu37.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu37.txt
:language: none
```

{download}`Download dmu37 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu37.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu37, dmu37_makespan, dmu37_makespan_is_optimal

machine_matrix, processing_times = dmu37
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu37 = load_instance("dmu37")

machine_matrix, processing_times = dmu37
```

### Solution

There is no solution for this instance in this project.
