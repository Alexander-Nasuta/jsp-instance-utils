## Instance `dmu23`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|40|15|4668|4668|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu23.txt
:language: none
```

{download}`Download dmu23 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu23.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu23.txt
:language: none
```

{download}`Download dmu23 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu23.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu23, dmu23_makespan, dmu23_makespan_is_optimal

machine_matrix, processing_times = dmu23
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu23 = load_instance("dmu23")

machine_matrix, processing_times = dmu23
```

### Solution

There is no solution for this instance in this project.
