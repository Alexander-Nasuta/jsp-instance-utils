from jsp_instance_utils.jsp_entropy_instance_generator import (
    generate_inter_instance_operation_entropy_instances,
    inter_instance_operation_entropy,
)

n_instances = 20
n_jobs = 6

# generate sets of instances, where the operations within the whole set have the given diversity (entropy):
# 0 means that all operations of the set are identical, 1 means that all operations of the set are unique.
for entropy in [0.2, 0.5, 0.8]:
    instances = generate_inter_instance_operation_entropy_instances(
        n_instances=n_instances,
        n_jobs=n_jobs,
        n_machines=6,
        entropy=entropy,
        # high entropies need many unique operations and therefore a large maximal processing time.
        # n_instances * n_jobs is always sufficient.
        max_processing_time=n_instances * n_jobs,
        seed=42,  # for reproducible instances
    )

    # an operation is identified by its machine and its processing time
    unique_operations = {
        (machine, processing_time)
        for machines, processing_times in instances
        for machine, processing_time in zip(machines.ravel().tolist(), processing_times.ravel().tolist())
    }

    print(f"target entropy: {entropy}, "
          f"actual entropy: {inter_instance_operation_entropy(instances):.3f}, "
          f"unique operations: {len(unique_operations)} of {instances[:, 0].size}")

if __name__ == '__main__':
    pass
