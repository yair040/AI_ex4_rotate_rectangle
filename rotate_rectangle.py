import matplotlib.pyplot as plt
import numpy as np

# Turns on interactive mode.
# Figures update dynamically during the loop without blocking Python.
# Essential for real-time/animated plots without FuncAnimation.
plt.ion()
# Add figure, the container that contains objects (like Axes object below) that we can draw on them.
fig = plt.figure()
# Adds a single set of axes to the figure above.
# 111 means 1 row × 1 column, first subplot.
# ax is the Axes object where we actually draw lines and points.
ax = fig.add_subplot(111)
plt.title("Rotate Rectangle", color='red')

# Creates an empty line object for the plot.
# 'b-' → blue solid line.
# line, = ... unpacks the Line2D object from the list returned by plot().
# Will be updated in the loop with new x/y data.
# line is a list of Line2D objects. Without the comma, line will be a list.
# with the comma the line will be Line2D object (matplotlib.lines.Line2D).
# Line2D object has methods like set_data.
# if we don't put the comma, we will get a list and instead using 
# line.set_data(x, y) we need to use line[0].set_data(x, y) etc.
line, = ax.plot([], [], 'b-')         # line connecting points
# Creates an empty scatter plot for points.
# color='red' → points will be red.
# scatter is a PathCollection object that will be updated in the loop.
scatter = ax.scatter([], [], color='red')  # points

# Define the points of the rectangle. First point appears also last to close the shape for the lines.
points = np.array([[2,1],[2,-1],[-2,-1],[-2,1],[2,1]])

# rotation angel 0.00.for each iteration.
theta= np.pi/128
# The rotation matrix.
R= np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])

for i in range(200):   
    # update line and scatter
    # put in line all rows first column (x) and all rows second column (y).
    line.set_data(points[:,0], points[:,1])
    # the same for scatter to show the points.
    scatter.set_offsets(np.c_[points[:,0], points[:,1]])  # scatter uses set_offsets for new points
    
    # Recomputes the data limits (min/max of x and y) for the axes based on the new data.
    # Ensures the axes scale correctly as points are added.
    ax.relim()
    # Adjusts the view of the axes according to the new limits computed by relim().
    # Ensures that new points are always visible in the plot.
    ax.autoscale_view()
    # gca() is Get Current Aspect, it returns the current axes object of the figure (the part of figure where data is shown).
    # On this object you call set_aspect with "equal" to define that scale of x and y is the same. 
    plt.gca().set_aspect('equal')
    ax.set_xlim(-2.5, 2.5)       # manually fix x-limits
    ax.set_ylim(-2.5, 2.5)       # manually fix y-limits
    plt.draw()
    # Pauses for 0.5 seconds to let the GUI refresh and to see the animation.
    # Also gives time for the window to respond to events (resize, move, close).
    plt.pause(0.01)
    # points is 5X2 matrix, R is 2X2 matrix. The result is 5X2 matrix, the new points.
    points = points @ R.T 

# Turns interactive mode off after the loop.
# Prevents further dynamic updates and restores normal blocking behavior.
plt.ioff()
# Creates a GUI window with your plots and renders everything drawn so far by previous commands.
plt.show()















