import matplotlib.pyplot as plt

# x values
x = [1, 2, 3, 4, 5]

# y values for y = x^2 and y = x^3
y1 = [i**2 for i in x]
y2 = [i**3 for i in x]

# Plot both lines
plt.plot(x, y1, marker='o', label='y = x²')
plt.plot(x, y2, marker='s', label='y = x³')

# Add labels and title
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graphs of y = x² and y = x³')

# Show legend
plt.legend()

# Show the graph
plt.show()
