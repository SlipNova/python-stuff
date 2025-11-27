
from pulp import LpMaximize, LpProblem, LpVariable, lpSum

# Create the problem variable
prob = LpProblem("Maximize_Profit", LpMaximize)

# Create decision variables with bounds
x1 = LpVariable('x1', lowBound=15, upBound=342, cat='Continuous')
x2 = LpVariable('x2', lowBound=25, upBound=743, cat='Continuous')
x3 = LpVariable('x3', lowBound=35, upBound=689, cat='Continuous')
x4 = LpVariable('x4', lowBound=23, upBound=1255, cat='Continuous')
x5 = LpVariable('x5', lowBound=22, upBound=1178, cat='Continuous')

# Objective function (maximize profit)
prob += 356*x1 + 965*x2 + 645*x3 + 699*x4 + 834*x5, "Total Profit"

# Constraints
prob += 4.3*x1 + 1.4*x2 + 1.8*x3 + 3.9*x4 + 5.3*x5 <= 5685, "Constraint 1"
prob += 2.8*x1 + 1.5*x2 + 4.2*x3 + 2.1*x4 + 3.1*x5 <= 6235, "Constraint 2"
prob += 4.9*x1 + 1.3*x2 + 5.2*x3 + 3.3*x4 + 4.8*x5 <= 4522, "Constraint 3"
prob += 4.2*x1 + 5.1*x2 + 1.8*x3 + 3.4*x4 + 6.3*x5 <= 4287, "Constraint 4"
prob += 3.5*x1 + 7.2*x2 + 8.3*x3 + 2.8*x4 + 7.7*x5 <= 5343, "Constraint 5"
prob += 7.3*x1 + 2.7*x2 + 5.5*x3 + 6.2*x4 + 2.6*x5 <= 5113, "Constraint 6"

# Solve the problem
prob.solve()

# Print the results
print("Status:", prob.status)
print(f"x1 = {x1.varValue}")
print(f"x2 = {x2.varValue}")
print(f"x3 = {x3.varValue}")
print(f"x4 = {x4.varValue}")
print(f"x5 = {x5.varValue}")
print("Maximized Profit:", prob.objective.value())
