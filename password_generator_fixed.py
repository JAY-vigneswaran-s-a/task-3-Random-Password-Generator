import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import string
import pyperclip
import re
import sys

# ==================== BEGINNER VERSION (Command-Line) ====================

def get_valid_password_length():
    """Get and validate password length from user input."""
    while True:
        try:
            length = input("Enter password length (4-128): ").strip()
            length = int(length)
            if 4 <= length <= 128:
                return length
            else:
                print("Error: Password length must be between 4 and 128 characters.")
        except ValueError:
            print("Error: Please enter a valid number.")

def get_character_preferences():
    """Get user preferences for character types."""
    print("\nSelect character types to include:")
    print("1. Letters (a-z, A-Z)")
    print("2. Numbers (0-9)")
    print("3. Symbols (!@#$%^&*()_+-=)")
    print("4. All of the above")
    
    while True:
        choice = input("Enter your choice (1-4): ").strip()
        if choice == '1':
            return {'letters': True, 'numbers': False, 'symbols': False}
        elif choice == '2':
            return {'letters': False, 'numbers': True, 'symbols': False}
        elif choice == '3':
            return {'letters': False, 'numbers': False, 'symbols': True}
        elif choice == '4':
            return {'letters': True, 'numbers': True, 'symbols': True}
        else:
            print("Error: Please enter a valid choice (1-4).")

def build_character_set_beginner(preferences):
    """Build character set based on user preferences."""
    char_set = ""
    
    if preferences['letters']:
        char_set += string.ascii_letters  # a-z, A-Z
    
    if preferences['numbers']:
        char_set += string.digits  # 0-9
    
    if preferences['symbols']:
        char_set += "!@#$%^&*()_+-="  # Common symbols
    
    return char_set

def generate_password_beginner(length, char_set):
    """Generate a random password of specified length."""
    if not char_set:
        raise ValueError("Character set cannot be empty")
    
    password = []
    for _ in range(length):
        password.append(random.choice(char_set))
    
    return ''.join(password)

def calculate_password_strength(password):
    """Calculate password strength for command-line version."""
    score = 0
    
    # Length score
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    
    # Character variety score
    if re.search(r'[a-z]', password):
        score += 1
    if re.search(r'[A-Z]', password):
        score += 1
    if re.search(r'\d', password):
        score += 1
    if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password):
        score += 1
    
    # Determine strength
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    elif score <= 6:
        return "Strong"
    else:
        return "Very Strong"

def beginner_version():
    """Beginner command-line password generator."""
    print("\n=== BEGINNER: Random Password Generator ===")
    print("Generate secure passwords with custom criteria.\n")
    
    try:
        # Get user preferences
        length = get_valid_password_length()
        preferences = get_character_preferences()
        
        # Build character set
        char_set = build_character_set_beginner(preferences)
        
        # Generate password
        password = generate_password_beginner(length, char_set)
        
        # Calculate strength
        strength = calculate_password_strength(password)
        
        # Display results
        print(f"\nGenerated Password: {password}")
        print(f"Password Length: {length}")
        print(f"Password Strength: {strength}")
        print(f"Character Types: {', '.join([k.capitalize() for k, v in preferences.items() if v])}")
        
        # Ask if user wants to generate another password
        while True:
            again = input("\nGenerate another password? (y/n): ").strip().lower()
            if again in ['y', 'yes']:
                beginner_version()  # Restart the program
                return
            elif again in ['n', 'no']:
                return
            else:
                print("Please enter 'y' or 'n'.")
                
    except KeyboardInterrupt:
        print("\n\nReturning to main menu...")
        return
    except Exception as e:
        print(f"An error occurred: {e}")
        return

# ==================== ADVANCED VERSION (GUI) ====================

class AdvancedPasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("800x800")
        self.root.resizable(True, True)
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Variables
        self.password_var = tk.StringVar()
        self.length_var = tk.IntVar(value=16)
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_numbers = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)
        self.exclude_similar = tk.BooleanVar(value=False)
        self.exclude_chars = tk.StringVar()
        self.password_history = []
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Advanced Password Generator", 
                                font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Password Display Frame
        password_frame = ttk.LabelFrame(main_frame, text="Generated Password", padding="10")
        password_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        self.password_entry = ttk.Entry(password_frame, textvariable=self.password_var, 
                                       font=('Courier', 14), width=60)
        self.password_entry.grid(row=0, column=0, padx=(0, 10))
        
        # Bind key release to update strength when typing
        self.password_entry.bind('<KeyRelease>', self.on_key_release)
        
        copy_btn = ttk.Button(password_frame, text="Copy", command=self.copy_password)
        copy_btn.grid(row=0, column=1)
        
        # Strength Indicator
        self.strength_label = tk.Label(password_frame, text="Strength: ", font=('Arial', 10))
        self.strength_label.grid(row=1, column=0, columnspan=2, pady=(5, 0))
        
        # Settings Frame
        settings_frame = ttk.LabelFrame(main_frame, text="Password Settings", padding="10")
        settings_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Length setting
        ttk.Label(settings_frame, text="Password Length:").grid(row=0, column=0, sticky=tk.W, pady=5)
        length_scale = ttk.Scale(settings_frame, from_=8, to=64, variable=self.length_var, 
                                orient=tk.HORIZONTAL, length=300)
        length_scale.grid(row=0, column=1, pady=5)
        self.length_label = ttk.Label(settings_frame, text="16")
        self.length_label.grid(row=0, column=2, pady=5)
        length_scale.configure(command=self.update_length_label)
        
        # Character type checkboxes
        ttk.Label(settings_frame, text="Character Types:").grid(row=1, column=0, sticky=tk.W, pady=(10, 5))
        
        char_frame = ttk.Frame(settings_frame)
        char_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        ttk.Checkbutton(char_frame, text="Uppercase (A-Z)", variable=self.include_uppercase).grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Checkbutton(char_frame, text="Lowercase (a-z)", variable=self.include_lowercase).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        ttk.Checkbutton(char_frame, text="Numbers (0-9)", variable=self.include_numbers).grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(5, 0))
        ttk.Checkbutton(char_frame, text="Symbols (!@#$%)", variable=self.include_symbols).grid(row=1, column=1, sticky=tk.W, padx=(0, 10), pady=(5, 0))
        
        # Exclusion options
        ttk.Label(settings_frame, text="Exclusions:").grid(row=3, column=0, sticky=tk.W, pady=(15, 5))
        
        exclude_frame = ttk.Frame(settings_frame)
        exclude_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        ttk.Checkbutton(exclude_frame, text="Exclude ambiguous ({}[]()<>)", 
                       variable=self.exclude_ambiguous).grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Checkbutton(exclude_frame, text="Exclude similar (il1Lo0O)", 
                       variable=self.exclude_similar).grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(5, 0))
        
        ttk.Label(settings_frame, text="Custom exclude characters:").grid(row=5, column=0, sticky=tk.W, pady=(10, 5))
        self.exclude_entry = ttk.Entry(settings_frame, textvariable=self.exclude_chars, width=40)
        self.exclude_entry.grid(row=5, column=1, columnspan=2, pady=(10, 5))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(0, 20))
        
        generate_btn = ttk.Button(button_frame, text="Generate Password", command=self.generate_password)
        generate_btn.grid(row=0, column=0, padx=(0, 10))
        
        clear_btn = ttk.Button(button_frame, text="Clear", command=self.clear_password)
        clear_btn.grid(row=0, column=1)
        
        # History Frame
        history_frame = ttk.LabelFrame(main_frame, text="Password History", padding="10")
        history_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        self.history_text = scrolledtext.ScrolledText(history_frame, height=8, width=80, font=('Courier', 10))
        self.history_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        clear_history_btn = ttk.Button(history_frame, text="Clear History", command=self.clear_history)
        clear_history_btn.grid(row=1, column=0, pady=(5, 0))
        
    def on_key_release(self, event):
        """Handle key release event to update strength."""
        self.update_strength_display()
        # Add to history when user stops typing (after a short delay)
        self.root.after(500, self.check_and_add_to_history)
        
    def check_and_add_to_history(self):
        """Check if password should be added to history."""
        password = self.password_var.get()
        if password and len(password) >= 4:  # Only add passwords with 4+ characters
            # Check if this password is already the last one in history
            if not self.password_history or self.password_history[-1] != password:
                self.add_to_history(password)
    
    def update_strength_display(self):
        """Update strength indicator based on current password."""
        password = self.password_var.get()
        if password:
            strength, color = self.calculate_strength(password)
            self.strength_label.config(text=f"Strength: {strength}", foreground=color)
        else:
            self.strength_label.config(text="Strength: ", foreground="black")
        
    def update_length_label(self, value):
        self.length_label.config(text=str(int(float(value))))
        
    def build_character_set(self):
        """Build character set based on user preferences."""
        char_set = ""
        
        if self.include_uppercase.get():
            char_set += string.ascii_uppercase
        if self.include_lowercase.get():
            char_set += string.ascii_lowercase
        if self.include_numbers.get():
            char_set += string.digits
        if self.include_symbols.get():
            char_set += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Apply exclusions
        if self.exclude_ambiguous.get():
            char_set = char_set.translate(str.maketrans('', '', '{}[]()<>'))
        
        if self.exclude_similar.get():
            char_set = char_set.translate(str.maketrans('', '', 'il1Lo0O'))
        
        custom_exclude = self.exclude_chars.get()
        if custom_exclude:
            char_set = char_set.translate(str.maketrans('', '', custom_exclude))
        
        return char_set
    
    def generate_password(self):
        """Generate a password based on user settings."""
        # Validate at least one character type is selected
        if not any([self.include_uppercase.get(), self.include_lowercase.get(), 
                   self.include_numbers.get(), self.include_symbols.get()]):
            messagebox.showerror("Error", "Please select at least one character type.")
            return
        
        char_set = self.build_character_set()
        
        if not char_set:
            messagebox.showerror("Error", "No characters available after exclusions.")
            return
        
        length = self.length_var.get()
        
        # Generate password ensuring at least one character from each selected type
        password_chars = []
        
        if self.include_uppercase.get():
            uppercase_chars = [c for c in string.ascii_uppercase if c in char_set]
            if uppercase_chars:
                password_chars.append(random.choice(uppercase_chars))
        
        if self.include_lowercase.get():
            lowercase_chars = [c for c in string.ascii_lowercase if c in char_set]
            if lowercase_chars:
                password_chars.append(random.choice(lowercase_chars))
        
        if self.include_numbers.get():
            number_chars = [c for c in string.digits if c in char_set]
            if number_chars:
                password_chars.append(random.choice(number_chars))
        
        if self.include_symbols.get():
            symbol_chars = [c for c in "!@#$%^&*()_+-=[]{}|;:,.<>?" if c in char_set]
            if symbol_chars:
                password_chars.append(random.choice(symbol_chars))
        
        # Fill remaining length with random characters
        remaining_length = length - len(password_chars)
        if remaining_length > 0:
            password_chars.extend(random.choices(char_set, k=remaining_length))
        
        # Shuffle the password
        random.shuffle(password_chars)
        password = ''.join(password_chars)
        
        # Update display
        self.password_var.set(password)
        self.update_strength_display()
        self.add_to_history(password)
    
    def calculate_strength(self, password):
        """Calculate password strength."""
        score = 0
        
        # Length score
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1
        
        # Character variety score
        if re.search(r'[a-z]', password):
            score += 1
        if re.search(r'[A-Z]', password):
            score += 1
        if re.search(r'\d', password):
            score += 1
        if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password):
            score += 1
        
        # Determine strength
        if score <= 2:
            return "Weak", "red"
        elif score <= 4:
            return "Medium", "orange"
        elif score <= 6:
            return "Strong", "green"
        else:
            return "Very Strong", "darkgreen"
    
    def copy_password(self):
        """Copy password to clipboard."""
        password = self.password_var.get()
        if password:
            try:
                pyperclip.copy(password)
                messagebox.showinfo("Success", "Password copied to clipboard!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to copy to clipboard: {e}")
        else:
            messagebox.showwarning("Warning", "No password to copy!")
    
    def clear_password(self):
        """Clear the password field."""
        self.password_var.set("")
        self.strength_label.config(text="Strength: ", foreground="black")
    
    def add_to_history(self, password):
        """Add password to history."""
        self.password_history.append(password)
        if len(self.password_history) > 10:  # Keep only last 10 passwords
            self.password_history.pop(0)
        
        self.update_history_display()
    
    def update_history_display(self):
        """Update the history display."""
        self.history_text.delete(1.0, tk.END)
        for i, password in enumerate(self.password_history, 1):
            self.history_text.insert(tk.END, f"{i}. {password}\n")
    
    def clear_history(self):
        """Clear password history."""
        self.password_history.clear()
        self.history_text.delete(1.0, tk.END)

def advanced_version():
    """Advanced GUI password generator."""
    root = tk.Tk()
    app = AdvancedPasswordGenerator(root)
    root.mainloop()

# ==================== MAIN MENU ====================

def main_menu():
    """Main menu to choose between beginner and advanced versions."""
    while True:
        print("\n" + "="*50)
        print("    PASSWORD GENERATOR - COMPLETE VERSION")
        print("="*50)
        print("\nChoose your version:")
        print("1. Beginner Version (Command-Line)")
        print("2. Advanced Version (GUI)")
        print("3. Exit")
        print("-"*50)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\nStarting Beginner Version...")
            beginner_version()
        elif choice == '2':
            print("\nStarting Advanced Version...")
            print("(GUI window will open in a new window)")
            advanced_version()
        elif choice == '3':
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\nError: Please enter a valid choice (1-3).")

if __name__ == "__main__":
    main_menu()
