# Instance Generator

The instance generator is a tool that generates JSP instances. 
The instances are generated based on the parameters provided to the generator function.

```{eval-rst} 
.. automodule:: jsp_instance_utils.jsp_instance_generator
   :members:

```

## Instances with a given Entropy

These generators create sets of instances with a given diversity of operations or jobs, according to [Kemmerling et al.](https://preprints.inggrid.org/repository/view/21/).
The diversity is measured by the Shannon entropy and ranges from 0 (all operations or jobs are identical) to 1 (all operations or jobs are unique).

```python
from jsp_instance_utils.jsp_entropy_instance_generator import (
    generate_intra_instance_operation_entropy_instances,
    intra_instance_operation_entropy,
)

# 10 instances with 6 jobs and 6 machines
instances = generate_intra_instance_operation_entropy_instances(
    n_instances=10, n_jobs=6, n_machines=6, entropy=0.5, seed=42
)

for instance in instances:
    machine_matrix, processing_times = instance
    print(intra_instance_operation_entropy(instance))  # approximately 0.5
```

```{warning}
In the generated instances, a job can visit a machine more than once and does not have to visit every machine.
The OR-tools solver of this package ({py:func}`jsp_instance_utils.jsp_or_tools_solver.solve_jsp`) supports such instances.
Other tools, for example reinforcement learning environments, may expect that every job visits every machine exactly once and
may not work with these instances.
```

```{eval-rst} 
.. automodule:: jsp_instance_utils.jsp_entropy_instance_generator
   :members:

```
