## Instance `swv14`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|50|10|2968|2968|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/swv14.txt
:language: none
```

{download}`Download swv14 in standard format (.txt) <../../../../resources/jsp_instances/standard/swv14.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/swv14.txt
:language: none
```

{download}`Download swv14 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/swv14.txt>`

### Python Import

```python
from jsp_instance_utils.instances import swv14, swv14_makespan, swv14_makespan_is_optimal

machine_matrix, processing_times = swv14
```

```python
from jsp_instance_utils.instance_loader import load_instance

swv14 = load_instance("swv14")

machine_matrix, processing_times = swv14
```

### Solution

There is no solution for this instance in this project.
