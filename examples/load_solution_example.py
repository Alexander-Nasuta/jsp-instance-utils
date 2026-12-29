from jsp_instance_utils.instance_loader import load_instance
from jsp_instance_utils.instances import ft06_makespan
from jsp_instance_utils.solution_loader import available_solutions, evaluate_solution, load_solution, solution_source

# load an instance and its best known solution by name
ft06 = load_instance("ft06")
start_times = load_solution("ft06")

print(f"""
The start times of the operations of instance 'ft06' are:
{start_times}

source of the solution: {solution_source("ft06")}
""")

# check that the solution is valid and calculate its makespan
makespan = evaluate_solution(ft06, start_times)
assert makespan == ft06_makespan
print(f"makespan: {makespan}")

print(f"number of available solutions: {len(available_solutions())}")

if __name__ == '__main__':
    pass
