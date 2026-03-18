# robot_control.py
from sensors import read_distance_sensors
from movement import move_forward, turn_left, turn_right, stop

def main():
    sensors = read_distance_sensors()
    front = sensors['front']
    left = sensors['left']
    right = sensors['right']

    if front < 20:
        stop()
        if left > right:
            turn_left()
        else:
            turn_right()
    else:
        move_forward()

if __name__ == "__main__":
    main()
