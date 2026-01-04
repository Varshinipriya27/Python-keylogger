from pynput import keyboard  # Correct import statement


def on_press(key):
    try:
        print(f'key {key.char}')
    except AttributeError:
        print(f'{key} ')

def on_release(key):
    if key == keyboard.Key.esc:
        print('Exiting program')    
        return False

with keyboard.Listener(on_press=on_press,on_release=on_release) as listener:
    listener.join()        
