## Instance `dmu57`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|30|20|4462|4643|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu57.txt
:language: none
```

{download}`Download dmu57 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu57.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu57.txt
:language: none
```

{download}`Download dmu57 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu57.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu57, dmu57_makespan, dmu57_makespan_is_optimal

machine_matrix, processing_times = dmu57
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu57 = load_instance("dmu57")

machine_matrix, processing_times = dmu57
```

### Solution

There is no solution for this instance in this project.
