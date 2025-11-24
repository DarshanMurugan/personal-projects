import tkinter as tk
import random
import time

class TypingSpeedTest:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Typing Speed Test")
        self.start_time = None
        self.paragraph = ""
        self.create_widgets()
        self.root.mainloop()

    def create_widgets(self):
        # Paragraph length selection
        self.length_label = tk.Label(self.root, text="Number of words in paragraph:")
        self.length_label.pack()
        
        self.length_entry = tk.Entry(self.root)
        self.length_entry.pack()

        self.generate_button = tk.Button(self.root, text="Generate Paragraph", command=self.generate_paragraph)
        self.generate_button.pack()

        # Display generated paragraph
        self.paragraph_label = tk.Label(self.root, text="Generated Paragraph:")
        self.paragraph_label.pack()

        self.paragraph_display = tk.Text(self.root, height=5, wrap=tk.WORD, state=tk.DISABLED)
        self.paragraph_display.pack()

        # Typing area
        self.typing_label = tk.Label(self.root, text="Type the paragraph below:")
        self.typing_label.pack()

        self.typing_area = tk.Text(self.root, height=5, wrap=tk.WORD)
        self.typing_area.pack()

        # Buttons
        self.start_button = tk.Button(self.root, text="Start Typing", command=self.start_typing)
        self.start_button.pack()

        self.submit_button = tk.Button(self.root, text="Submit", command=self.submit_typing)
        self.submit_button.pack()

        # Results display
        self.results_label = tk.Label(self.root, text="Results:")
        self.results_label.pack()

        self.results_display = tk.Text(self.root, height=5, wrap=tk.WORD, state=tk.DISABLED)
        self.results_display.pack()

    def generate_paragraph(self):
        try:
            num_words = int(self.length_entry.get())
        except ValueError:
            self.paragraph_display.config(state=tk.NORMAL)
            self.paragraph_display.delete("1.0", tk.END)
            self.paragraph_display.insert(tk.END, "Please enter a valid number.")
            self.paragraph_display.config(state=tk.DISABLED)
            return

        word_list = ["the", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog"]
        self.paragraph = " ".join(random.choices(word_list, k=num_words))

        self.paragraph_display.config(state=tk.NORMAL)
        self.paragraph_display.delete("1.0", tk.END)
        self.paragraph_display.insert(tk.END, self.paragraph)
        self.paragraph_display.config(state=tk.DISABLED)

    def start_typing(self):
        self.start_time = time.time()
        self.typing_area.delete("1.0", tk.END)

    def submit_typing(self):
        if not self.start_time:
            self.results_display.config(state=tk.NORMAL)
            self.results_display.delete("1.0", tk.END)
            self.results_display.insert(tk.END, "Please start typing first.")
            self.results_display.config(state=tk.DISABLED)
            return

        end_time = time.time()
        typed_text = self.typing_area.get("1.0", tk.END).strip()

        elapsed_time = end_time - self.start_time
        elapsed_minutes = elapsed_time / 60

        word_count = len(typed_text.split())
        wpm = word_count / elapsed_minutes

        errors = 0
        typed_words = typed_text.split()
        original_words = self.paragraph.split()

        for i, word in enumerate(typed_words):
            if i >= len(original_words) or word != original_words[i]:
                errors += 1
        
        accuracy = ((len(typed_words) - errors) / max(len(original_words), 1)) * 100

        self.results_display.config(state=tk.NORMAL)
        self.results_display.delete("1.0", tk.END)
        self.results_display.insert(tk.END, f"Words Per Minute (WPM): {wpm:.2f}\n")
        self.results_display.insert(tk.END, f"Accuracy: {accuracy:.2f}%\n")
        self.results_display.insert(tk.END, f"Errors: {errors}\n")
        self.results_display.config(state=tk.DISABLED)

# Run the Typing Speed Test application
TypingSpeedTest()
