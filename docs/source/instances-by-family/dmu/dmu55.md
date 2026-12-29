## Instance `dmu55`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|30|15|4191|4258|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu55.txt
:language: none
```

{download}`Download dmu55 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu55.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu55.txt
:language: none
```

{download}`Download dmu55 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu55.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu55, dmu55_makespan, dmu55_makespan_is_optimal

machine_matrix, processing_times = dmu55
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu55 = load_instance("dmu55")

machine_matrix, processing_times = dmu55
```

### Solution

There is no solution for this instance in this project.
