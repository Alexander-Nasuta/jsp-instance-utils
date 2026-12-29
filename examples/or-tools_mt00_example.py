from jsp_instance_utils.instances import mt00, mt00_makespan, mt00_n_machines
from jsp_instance_utils.jsp_or_tools_solver import solve_jsp

# the jobs of the mt instances have different numbers of operations. Shorter jobs are padded with -1.
machine_matrix, processing_times = mt00
is_operation = machine_matrix >= 0  # False for padding

print(f"jobs: {len(machine_matrix)}, machines: {mt00_n_machines}, operations: {is_operation.sum()}")

# solve the instance with a time limit and a limited number of cpu cores. The solver ignores the padding.
makespan, status, _, info = solve_jsp(
    jsp_instance=mt00,
    plot_results=False,  # the instance is too large for a readable gantt chart in the console
    time_limit=60,  # in seconds
    num_workers=4,  # number of parallel search workers (threads)
)

# the status is "OPTIMAL" if the solution is proven to be optimal and
# "FEASIBLE" if the time limit was reached before that. In that case, the best solution found so far is returned.
print(f"makespan: {makespan} ({status} solution)")
print(f"best known makespan: {mt00_makespan}")
print(f"solving duration: {info['solving_duration']:.2f} sec")

if __name__ == '__main__':
    pass
