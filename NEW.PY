functions = []
for i in range(4):
    functions.append(lambda: i * 10)

# You expect [0, 10, 20, 30]
# You get [30, 30, 30, 30]
print([f() for f in functions])
