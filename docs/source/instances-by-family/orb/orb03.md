## Instance `orb03`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|10|10|1005|1005|yes|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

```{literalinclude} ../../../../resources/jsp_instances/standard/orb03.txt
:language: none
```

{download}`Download orb03 in standard format (.txt) <../../../../resources/jsp_instances/standard/orb03.txt>`

### Taillard Format

The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1.

```{literalinclude} ../../../../resources/jsp_instances/taillard/orb03.txt
:language: none
```

{download}`Download orb03 in Taillard format (.txt) <../../../../resources/jsp_instances/taillard/orb03.txt>`

### Python Import

```python
from jsp_instance_utils.instances import orb03, orb03_makespan, orb03_makespan_is_optimal

machine_matrix, processing_times = orb03
```

```python
from jsp_instance_utils.instance_loader import load_instance

orb03 = load_instance("orb03")

machine_matrix, processing_times = orb03
```

### Solution

The following solution has a makespan of 1005. Source: computed with OR-Tools (CP-SAT).

```{raw} html
<div class="highlight"><pre style="line-height:1.2">         ╔═════════════════════════════════════════════════════════════════╗
Job 0    ║            <span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█     </span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(42,220,220)">█    </span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(156,250,163)">█     </span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█  </span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█      </span>║ Machine 0   <span style="color:rgb(127,0,255)">█</span>
Job 1    ║<span style="color:rgb(127,0,255)">█   </span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█ </span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█                           </span>║ Machine 1   <span style="color:rgb(71,86,251)">█</span>
Job 2    ║                        <span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█ </span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,0,0)">█</span>║ Machine 2   <span style="color:rgb(15,162,239)">█</span>
Job 3    ║<span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█     </span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█  </span><span style="color:rgb(127,0,255)">█   </span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█    </span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█  </span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█                  </span>║ Machine 3   <span style="color:rgb(42,220,220)">█</span>
Job 4    ║           <span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█     </span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█  </span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█ </span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█      </span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█  </span>║ Machine 4   <span style="color:rgb(98,250,195)">█</span>
Job 5    ║   <span style="color:rgb(71,86,251)">█ </span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█  </span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█ </span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█    </span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█             </span>║ Machine 5   <span style="color:rgb(156,250,163)">█</span>
Job 6    ║         <span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█    </span><span style="color:rgb(98,250,195)">█       </span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█       </span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█  </span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█       </span>║ Machine 6   <span style="color:rgb(212,220,127)">█</span>
Job 7    ║<span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,0,0)">█                </span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█                    </span>║ Machine 7   <span style="color:rgb(255,162,86)">█</span>
Job 8    ║                        <span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█      </span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█</span><span style="color:rgb(71,86,251)">█  </span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(156,250,163)">█</span><span style="color:rgb(156,250,163)">█</span>║ Machine 8   <span style="color:rgb(255,86,43)">█</span>
Job 9    ║ <span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█</span><span style="color:rgb(127,0,255)">█            </span><span style="color:rgb(15,162,239)">█</span><span style="color:rgb(15,162,239)">█     </span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█</span><span style="color:rgb(42,220,220)">█ </span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(98,250,195)">█</span><span style="color:rgb(71,86,251)">█  </span><span style="color:rgb(156,250,163)">█ </span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█</span><span style="color:rgb(255,162,86)">█ </span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█</span><span style="color:rgb(255,86,43)">█ </span><span style="color:rgb(255,0,0)">█</span><span style="color:rgb(255,0,0)">█      </span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span><span style="color:rgb(212,220,127)">█</span>║ Machine 9   <span style="color:rgb(255,0,0)">█</span>
         ╚╦════╤════╤════╤════╤════╦════╤════╤════╤════╤════╦════╤════╤════╝
          0.0                      386.9                    773.8          </pre></div>
```

#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible.

```{literalinclude} ../../../../resources/jsp_instances_solutions/orb/orb03/orb03_solution.txt
:language: none
```

{download}`Download the solution of orb03 in text format (.txt) <../../../../resources/jsp_instances_solutions/orb/orb03/orb03_solution.txt>`

#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console.

```{literalinclude} ../../../../resources/jsp_instances_solutions/orb/orb03/orb03_solution.py
:language: python
```

#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("orb03")
```
