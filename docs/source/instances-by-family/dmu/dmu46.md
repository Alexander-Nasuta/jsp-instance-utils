## Instance `dmu46`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|20|20|3780|4035|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu46.txt
:language: none
```

{download}`Download dmu46 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu46.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu46.txt
:language: none
```

{download}`Download dmu46 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu46.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu46, dmu46_makespan, dmu46_makespan_is_optimal

machine_matrix, processing_times = dmu46
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu46 = load_instance("dmu46")

machine_matrix, processing_times = dmu46
```

### Solution

There is no solution for this instance in this project.
