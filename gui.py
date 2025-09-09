import tkinter as tk

class GUI:
    def __init__(self, base_station):
        self.base_station = base_station
        self.root = tk.Tk()
        self.root.title("Soldier Monitoring")

        # Make the frame take the whole window
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Create a frame for the canvas and text widget
        frame = tk.Frame(self.root)
        frame.grid(row=0, column=0, sticky="nsew")
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=3)  # Give more weight to the canvas
        frame.grid_columnconfigure(1, weight=1)

        # Create a canvas for displaying soldier icons and movements
        self.canvas = tk.Canvas(frame, bg='white')
        self.canvas.grid(row=0, column=0, sticky="nsew")

        # Create a text widget for displaying soldier vitals with wrapping
        self.text_widget = tk.Text(frame, wrap=tk.WORD)
        self.text_widget.grid(row=0, column=1, sticky="nsew", padx=10)

        # Load soldier icon image (replace with your image path)
        self.soldier_icon = tk.PhotoImage(file="images/soldier.png")
        self.icon_size = 100  
        self.soldier_icons = {}  # Empty dictionary to store icon references
        self.colored_icons = {}  # Store references to colored icons
        self.soldier_buttons = {} # To store references to soldier buttons
        

        self.update_display()

    def update_display(self):
        self.canvas.delete("all")
        self.text_widget.delete("1.0", tk.END)

        canvas_width = self.canvas.winfo_width()  
        canvas_height = self.canvas.winfo_height() 

        for name, data in self.base_station.soldiers_data.items():
            location = data.get('location', (0, 0))
            state = data.get('state', 'N/A')
            vitals = data.get('vitals', [0, 0, 0])

            x = max(self.icon_size // 2, min(canvas_width - self.icon_size // 2, (location[0] + 5) / 10 * canvas_width))
            y = max(self.icon_size // 2, min(canvas_height - self.icon_size // 2, (location[1] + 5) / 10 * canvas_height))

            # button = tk.Button(self.canvas, text="Check Others", command=lambda n=name: self.show_other_vitals(n))
            # button_window = self.canvas.create_window(x, y + self.icon_size//2 + 30, window=button)
            # self.soldier_buttons[name] = button_window
    
            # Resize the icon
            resized_icon = self.soldier_icon.subsample(int(self.soldier_icon.width() / self.icon_size))
            
            # Create colored icon based on state
            if state in ['abnormal']:
                color = "red"
            else:
                color = "blue"
            
            colored_icon = self.create_colored_icon(resized_icon, color)
            self.colored_icons[name] = colored_icon  # Store the reference
            
            # Create the icon on the canvas
            icon_image = self.canvas.create_image(x, y, image=self.colored_icons[name], anchor=tk.CENTER)
            self.soldier_icons[name] = icon_image
            
            text_y1 = y + self.icon_size//2 + 5
            text_y2 = y + self.icon_size//2 + 20

            # Adjust text positions if they exceed canvas height
            if text_y2 > canvas_height - 5:
                # If the text goes beyond the canvas, place the text above the icon
                text_y1 = y - self.icon_size//2 - 20
                text_y2 = y - self.icon_size//2 - 5

                # Ensure text does not go beyond the top of the canvas
                if text_y1 < 5:
                    text_y1 = 5
                    text_y2 = 20
            
            # Add text below or above the icon
            self.canvas.create_text(x, text_y1, text=name, fill="black")
            self.canvas.create_text(x, text_y2, text=state, fill="black")
            
            # Update text widget with soldier vitals
            self.text_widget.insert(tk.END, f"{name} - Location: {location} - State: {state} - Vitals: {vitals}\n")
        
        self.root.after(1000, self.update_display)

    def create_colored_icon(self, icon, color):
        # Create a new image with the desired color
        colored_icon = tk.PhotoImage(width=icon.width(), height=icon.height())
        for x in range(icon.width()):
            for y in range(icon.height()):
                r, g, b = icon.get(x, y)
                if r + g + b > 0:  # If the pixel is not transparent
                    colored_icon.put(color, (x, y))
        return colored_icon

    def show_other_vitals(self, soldier_name):
        # Create a new top-level window
        vitals_window = tk.Toplevel(self.root)
        vitals_window.title(f"{soldier_name}'s View of Other Soldiers")

        # Create a text widget to display the vitals
        vitals_text = tk.Text(vitals_window, wrap=tk.WORD, width=50, height=20)
        vitals_text.pack(padx=10, pady=10)

        # Get the vitals data for other soldiers
        other_vitals = self.base_station.get_other_soldiers_vitals(soldier_name)

        # Display the vitals data
        for other_name, data in other_vitals.items():
            vitals_text.insert(tk.END, f"Soldier: {other_name}\n")
            vitals_text.insert(tk.END, f"Location: {data['location']}\n")
            vitals_text.insert(tk.END, f"State: {data['state']}\n")
            vitals_text.insert(tk.END, f"Vitals: {data['vitals']}\n\n")

    def run(self):
        self.root.mainloop()   