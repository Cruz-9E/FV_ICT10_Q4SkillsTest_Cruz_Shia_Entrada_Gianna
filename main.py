from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt
import logging

logging.getLogger('matplotlib').setLevel(logging.ERROR)

# Start with 0s so the graph is complete on load; you don't have to fill in the days one by one
days = np.array(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])
absences = np.zeros(5) 

def update_chart(event):
    day = document.getElementById("day_select")
    value = document.getElementById("absences")
    
    # Process input only if a button was clicked 
    if event is not None:
        input_text = value.value.strip()
        if input_text:
            try:
                idx = int(day.value)
                absences[idx] = float(input_text)
                # Clear input after adding
                value.value = ""
            except ValueError:
                pass

    # Generate graph
    fig, ax = plt.subplots(figsize=(8, 4), layout='constrained')
    ax.plot(days, absences, marker='o', linestyle='-', color='#6495ed', linewidth=2, markersize=8)
    
    ax.set_title("Weekly Attendance (Absences)", fontsize=14, fontweight='bold')
    ax.set_ylabel("Number of Absences")
    ax.set_ylim(-0.2, 10) 
    ax.grid(True, linestyle='--', alpha=0.6)
    
    # Display it in output
    output_div = document.getElementById("output")
    output_div.innerHTML = ""
    display(fig, target="output")

# Show the full graph immediately on page load
update_chart(None)