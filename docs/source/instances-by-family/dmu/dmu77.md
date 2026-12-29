## Instance `dmu77`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|50|20|6520|6723|unknown|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/dmu77.txt
:language: none
```

{download}`Download dmu77 in standard format (.txt) <../../../../resources/jsp_instances/standard/dmu77.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/dmu77.txt
:language: none
```

{download}`Download dmu77 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/dmu77.txt>`

### Python Import

```python
from jsp_instance_utils.instances import dmu77, dmu77_makespan, dmu77_makespan_is_optimal

machine_matrix, processing_times = dmu77
```

```python
from jsp_instance_utils.instance_loader import load_instance

dmu77 = load_instance("dmu77")

machine_matrix, processing_times = dmu77
```

### Solution

There is no solution for this instance in this project.
