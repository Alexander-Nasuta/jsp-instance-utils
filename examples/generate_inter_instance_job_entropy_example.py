from jsp_instance_utils.jsp_entropy_instance_generator import (
    generate_inter_instance_job_entropy_instances,
    inter_instance_job_entropy,
)

# generate sets of instances, where the jobs within the whole set have the given diversity (entropy):
# 0 means that all jobs of the set are identical, 1 means that all jobs of the set are unique.
for entropy in [0.2, 0.5, 0.8]:
    instances = generate_inter_instance_job_entropy_instances(
        n_instances=20,
        n_jobs=6,
        n_machines=6,
        entropy=entropy,
        max_processing_time=9,
        seed=42,  # for reproducible instances
    )

    # a job is identified by its sequence of operations
    jobs = [
        (tuple(job_machines.tolist()), tuple(job_processing_times.tolist()))
        for machines, processing_times in instances
        for job_machines, job_processing_times in zip(machines, processing_times)
    ]

    print(f"target entropy: {entropy}, "
          f"actual entropy: {inter_instance_job_entropy(instances):.3f}, "
          f"unique jobs: {len(set(jobs))} of {len(jobs)}")

if __name__ == '__main__':
    pass
