## Instance `dmu28`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|40|20|4692|4692|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu28.txt
:language: none
```

{download}`Download dmu28 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu28.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu28.txt
:language: none
```

{download}`Download dmu28 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu28.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu28, dmu28_makespan, dmu28_makespan_is_optimal

machine_matrix, processing_times = dmu28
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu28 = load_instance("dmu28")

machine_matrix, processing_times = dmu28
```

### Solution

There is no solution for this instance in this project.
