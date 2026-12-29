## Instance `swv03`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|20|10|1398|1398|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/swv03.txt
:language: none
```

{download}`Download swv03 in standard format (.txt) <../../../../resources/jsp_instances/standard/swv03.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/swv03.txt
:language: none
```

{download}`Download swv03 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/swv03.txt>`

### Python Import

```python
from jsp_instance_utils.instances import swv03, swv03_makespan, swv03_makespan_is_optimal

machine_matrix, processing_times = swv03
```

```python
from jsp_instance_utils.instance_loader import load_instance

swv03 = load_instance("swv03")

machine_matrix, processing_times = swv03
```

### Solution

There is no solution for this instance in this project.
