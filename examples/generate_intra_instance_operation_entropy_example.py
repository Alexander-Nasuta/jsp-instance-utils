from jsp_instance_utils.jsp_entropy_instance_generator import (
    generate_intra_instance_operation_entropy_instances,
    intra_instance_operation_entropy,
)
from jsp_instance_utils.jsp_or_tools_solver import solve_jsp

# generate instances, where the operations within each single instance have the given diversity (entropy):
# 0 means that all operations of an instance are identical, 1 means that all operations of an instance are unique.
instances = generate_intra_instance_operation_entropy_instances(
    n_instances=5,
    n_jobs=6,
    n_machines=6,
    entropy=0.5,
    max_processing_time=30,
    seed=42,  # for reproducible instances
)

print(f"shape: {instances.shape} (n_instances, 2, n_jobs, n_machines)")

for i, instance in enumerate(instances):
    print(f"entropy of instance {i}: {intra_instance_operation_entropy(instance):.3f}")

# Note: a job can visit a machine more than once and does not have to visit every machine.
machine_matrix, processing_times = instances[0]

print(f"""
The machine matrix of the first instance is:
{machine_matrix}

The processing times of the first instance are:
{processing_times}
""")

# the generated instances can be solved with the OR-tools solver
makespan, status, *_ = solve_jsp(jsp_instance=instances[0], plot_results=True, time_limit=30, num_workers=4)

print(f"makespan: {makespan} ({status} solution)")

if __name__ == '__main__':
    pass
