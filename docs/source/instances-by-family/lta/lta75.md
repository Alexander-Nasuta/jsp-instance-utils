## Instance `lta75`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|1000|100|531216|531216|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

This instance is too large to be displayed here.

[Download lta75 in standard format (.txt)](https://raw.githubusercontent.com/SchedulingLab/jsp-instances/729a14c47a1cbe6aacbd2d75bdee069e566cbd95/lta/lta75.txt)

### Taillard Format

This instance is too large to be displayed here.

### Python Import

```python
from jsp_instance_utils.instances import lta75, lta75_makespan, lta75_makespan_is_optimal

machine_matrix, processing_times = lta75
```

```python
from jsp_instance_utils.instance_loader import load_instance

lta75 = load_instance("lta75")

machine_matrix, processing_times = lta75
```

### Solution

There is no solution for this instance in this project.
