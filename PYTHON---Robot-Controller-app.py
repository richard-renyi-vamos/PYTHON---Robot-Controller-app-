# First, you need to install the library:
# pip install keyboard

import keyboard
import time

def main():
    """
    A simple command-line robot controller.
    Uses arrow keys for movement and 'q' to quit.
    """
    print("🤖 Robot Controller Activated!")
    print("---------------------------------")
    print("Use the ARROW KEYS to move the robot.")
    print("Press 'q' to quit the program.")
    print("---------------------------------")

    # This is the main control loop
    while True:
        try:
            # Check for key presses
            if keyboard.is_pressed('up arrow'):
                print("Command: MOVE FORWARD")
                # In a real application, you would send the command here.
                # Example: robot.move_forward()
                time.sleep(0.1) # Add a small delay to avoid spamming commands

            elif keyboard.is_pressed('down arrow'):
                print("Command: MOVE BACKWARD")
                # Example: robot.move_backward()
                time.sleep(0.1)

            elif keyboard.is_pressed('left arrow'):
                print("Command: TURN LEFT")
                # Example: robot.turn_left()
                time.sleep(0.1)

            elif keyboard.is_pressed('right arrow'):
                print("Command: TURN RIGHT")
                # Example: robot.turn_right()
                time.sleep(0.1)
                
            elif keyboard.is_pressed('space'):
                print("Command: STOP")
                # It's crucial to have a stop command!
                # Example: robot.stop()
                time.sleep(0.1)

            elif keyboard.is_pressed('q'):
                print("Deactivating controller. Goodbye!")
                break # Exit the loop and end the program

        except Exception as e:
            # This handles potential errors, like if the keyboard library has issues
            print(f"An error occurred: {e}")
            break

if __name__ == "__main__":
    main()
