# solution of the instance 'ft06' with a makespan of 55
# source: computed with OR-Tools (CP-SAT)
import pandas as pd
from jsp_vis.console import gantt_chart_console

df = pd.DataFrame([
    {'Task': 'Job 0', 'Start': 5, 'Finish': 6, 'Resource': 'Machine 2'},
    {'Task': 'Job 0', 'Start': 6, 'Finish': 9, 'Resource': 'Machine 0'},
    {'Task': 'Job 0', 'Start': 16, 'Finish': 22, 'Resource': 'Machine 1'},
    {'Task': 'Job 0', 'Start': 22, 'Finish': 29, 'Resource': 'Machine 3'},
    {'Task': 'Job 0', 'Start': 42, 'Finish': 45, 'Resource': 'Machine 5'},
    {'Task': 'Job 0', 'Start': 49, 'Finish': 55, 'Resource': 'Machine 4'},
    {'Task': 'Job 1', 'Start': 0, 'Finish': 8, 'Resource': 'Machine 1'},
    {'Task': 'Job 1', 'Start': 8, 'Finish': 13, 'Resource': 'Machine 2'},
    {'Task': 'Job 1', 'Start': 13, 'Finish': 23, 'Resource': 'Machine 4'},
    {'Task': 'Job 1', 'Start': 28, 'Finish': 38, 'Resource': 'Machine 5'},
    {'Task': 'Job 1', 'Start': 38, 'Finish': 48, 'Resource': 'Machine 0'},
    {'Task': 'Job 1', 'Start': 48, 'Finish': 52, 'Resource': 'Machine 3'},
    {'Task': 'Job 2', 'Start': 0, 'Finish': 5, 'Resource': 'Machine 2'},
    {'Task': 'Job 2', 'Start': 5, 'Finish': 9, 'Resource': 'Machine 3'},
    {'Task': 'Job 2', 'Start': 9, 'Finish': 17, 'Resource': 'Machine 5'},
    {'Task': 'Job 2', 'Start': 18, 'Finish': 27, 'Resource': 'Machine 0'},
    {'Task': 'Job 2', 'Start': 27, 'Finish': 28, 'Resource': 'Machine 1'},
    {'Task': 'Job 2', 'Start': 30, 'Finish': 37, 'Resource': 'Machine 4'},
    {'Task': 'Job 3', 'Start': 8, 'Finish': 13, 'Resource': 'Machine 1'},
    {'Task': 'Job 3', 'Start': 13, 'Finish': 18, 'Resource': 'Machine 0'},
    {'Task': 'Job 3', 'Start': 22, 'Finish': 27, 'Resource': 'Machine 2'},
    {'Task': 'Job 3', 'Start': 29, 'Finish': 32, 'Resource': 'Machine 3'},
    {'Task': 'Job 3', 'Start': 37, 'Finish': 45, 'Resource': 'Machine 4'},
    {'Task': 'Job 3', 'Start': 45, 'Finish': 54, 'Resource': 'Machine 5'},
    {'Task': 'Job 4', 'Start': 13, 'Finish': 22, 'Resource': 'Machine 2'},
    {'Task': 'Job 4', 'Start': 22, 'Finish': 25, 'Resource': 'Machine 1'},
    {'Task': 'Job 4', 'Start': 25, 'Finish': 30, 'Resource': 'Machine 4'},
    {'Task': 'Job 4', 'Start': 38, 'Finish': 42, 'Resource': 'Machine 5'},
    {'Task': 'Job 4', 'Start': 48, 'Finish': 51, 'Resource': 'Machine 0'},
    {'Task': 'Job 4', 'Start': 52, 'Finish': 53, 'Resource': 'Machine 3'},
    {'Task': 'Job 5', 'Start': 13, 'Finish': 16, 'Resource': 'Machine 1'},
    {'Task': 'Job 5', 'Start': 16, 'Finish': 19, 'Resource': 'Machine 3'},
    {'Task': 'Job 5', 'Start': 19, 'Finish': 28, 'Resource': 'Machine 5'},
    {'Task': 'Job 5', 'Start': 28, 'Finish': 38, 'Resource': 'Machine 0'},
    {'Task': 'Job 5', 'Start': 45, 'Finish': 49, 'Resource': 'Machine 4'},
    {'Task': 'Job 5', 'Start': 49, 'Finish': 50, 'Resource': 'Machine 2'},
])
num_of_machines = 6

if __name__ == '__main__':
    gantt_chart_console(df, num_of_machines)
