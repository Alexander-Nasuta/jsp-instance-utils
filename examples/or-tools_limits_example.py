from jsp_instance_utils.instances import ta01, ta01_makespan
from jsp_instance_utils.jsp_or_tools_solver import solve_jsp

# solve the instance with a time limit and a limited number of cpu cores
makespan, status, _, info = solve_jsp(
    jsp_instance=ta01,
    plot_results=True,
    time_limit=30,  # in seconds
    num_workers=4,  # number of parallel search workers (threads)
)

# the status is "OPTIMAL" if the solution is proven to be optimal and
# "FEASIBLE" if the time limit was reached before that. In that case, the best solution found so far is returned.
print(f"makespan: {makespan} ({status} solution)")
print(f"best known makespan: {ta01_makespan}")
print(f"solving duration: {info['solving_duration']:.2f} sec")

if __name__ == '__main__':
    pass
