import numpy as np

from jsp_instance_utils.jsp_or_tools_solver import solve_jsp

# custom instance with 10 jobs and 10 machines. The jobs have different numbers of operations.
# Jobs with fewer operations than the longest job are padded with -1 at the end, in both matrices.
custom_jsp_instance = np.array([
    # machine order (machines are indexed starting from 0)
    [
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],  # job 0 (10 operations, no padding)
        [2, 0, 5, 7, 1, 9, 4, -1, -1, -1],  # job 1 (7 operations)
        [1, 3, 0, 8, 6, -1, -1, -1, -1, -1],  # job 2 (5 operations)
        [4, 2, 4, 9, 7, 3, -1, -1, -1, -1],  # job 3 (6 operations, visits machine 4 twice)
        [9, 8, 7, 6, 5, 3, 2, 1, -1, -1],  # job 4 (8 operations)
        [5, 6, 1, -1, -1, -1, -1, -1, -1, -1],  # job 5 (3 operations)
        [3, 9, 2, 0, 8, 4, 1, 6, 7, -1],  # job 6 (9 operations)
        [7, 5, 8, 1, -1, -1, -1, -1, -1, -1],  # job 7 (4 operations)
        [6, 4, 0, 2, 9, 5, 3, 8, 1, 7],  # job 8 (10 operations, no padding)
        [8, 0, 3, 6, 0, 5, -1, -1, -1, -1],  # job 9 (6 operations, visits machine 0 twice)
    ],
    # processing times
    [
        [5, 8, 3, 9, 4, 7, 6, 2, 8, 5],  # job 0
        [7, 4, 9, 3, 6, 8, 5, -1, -1, -1],  # job 1
        [6, 9, 5, 7, 8, -1, -1, -1, -1, -1],  # job 2
        [8, 6, 4, 7, 9, 3, -1, -1, -1, -1],  # job 3
        [4, 7, 8, 5, 6, 9, 3, 7, -1, -1],  # job 4
        [9, 8, 7, -1, -1, -1, -1, -1, -1, -1],  # job 5
        [3, 6, 8, 7, 5, 4, 9, 2, 6, -1],  # job 6
        [8, 5, 9, 6, -1, -1, -1, -1, -1, -1],  # job 7
        [7, 3, 6, 5, 8, 4, 7, 6, 2, 9],  # job 8
        [6, 8, 5, 9, 4, 7, -1, -1, -1, -1],  # job 9
    ]
], dtype=np.int32)

# the solver ignores the padding
makespan, status, *_ = solve_jsp(
    jsp_instance=custom_jsp_instance,
    plot_results=True,
    time_limit=30,  # in seconds
    num_workers=4,  # number of parallel search workers (threads)
)

print(f"makespan: {makespan} ({status} solution)")

if __name__ == '__main__':
    pass
