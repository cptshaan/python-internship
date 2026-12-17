price_per_notebook = 45
budget = 500

total_cost_notebook = 7*price_per_notebook
print("total cost of 7 notebooks is:", total_cost_notebook)

max_notebooks = budget // price_per_notebook
print("maximum number of notebooks you can buy with 500 budget is:", max_notebooks)

leftover_budget = budget % price_per_notebook
print("leftover money after buying max number of notebooks is:", leftover_budget)