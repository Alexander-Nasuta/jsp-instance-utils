## Instance `swv10`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|20|15|1692|1743|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/swv10.txt
:language: none
```

{download}`Download swv10 in standard format (.txt) <../../../../resources/jsp_instances/standard/swv10.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/swv10.txt
:language: none
```

{download}`Download swv10 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/swv10.txt>`

### Python Import

```python
from jsp_instance_utils.instances import swv10, swv10_makespan, swv10_makespan_is_optimal

machine_matrix, processing_times = swv10
```

```python
from jsp_instance_utils.instance_loader import load_instance

swv10 = load_instance("swv10")

machine_matrix, processing_times = swv10
```

### Solution

There is no solution for this instance in this project.
