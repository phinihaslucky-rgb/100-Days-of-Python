from tkinter import *


# Function to convert miles into kilometers
def miles_to_km():

    # Get miles from input box and convert to float
    miles = float(miles_input.get())

    # Convert miles into kilometers and round the result
    km = round(miles * 1.609)

    # Update result label
    kilometer_result_label.config(text=f"{km}")


# Create window
window = Tk()

window.title("Miles to Kilometer Converter")

# Add padding around the window
window.config(padx=20, pady=20)


# Entry widget: User enters miles
miles_input = Entry(width=7)
miles_input.grid(column=1, row=0)


# Label: Miles
miles_label = Label(text="Miles")
miles_label.grid(column=2, row=0)


# Label: Is equal to
is_equal_label = Label(text="is equal to")
is_equal_label.grid(column=0, row=1)


# Label: Displays converted kilometers
kilometer_result_label = Label(text="0")
kilometer_result_label.grid(column=1, row=1)


# Label: Kilometers
km_label = Label(text="Km")
km_label.grid(column=2, row=1)


# Button: Calls conversion function when clicked
calculate_button = Button(
    text="Calculate",
    command=miles_to_km
)

calculate_button.grid(column=1, row=2)


# Keep window running
window.mainloop()