## Instance `dmu54`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|30|15|4277|4360|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu54.txt
:language: none
```

{download}`Download dmu54 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu54.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu54.txt
:language: none
```

{download}`Download dmu54 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu54.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu54, dmu54_makespan, dmu54_makespan_is_optimal

machine_matrix, processing_times = dmu54
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu54 = load_instance("dmu54")

machine_matrix, processing_times = dmu54
```

### Solution

There is no solution for this instance in this project.
