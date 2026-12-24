from controller import Robot

robot = Robot()
timestep = int(robot.getBasicTimeStep())

# ==============================
# Motors
# ==============================
left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")

left_motor.setPosition(float("inf"))
right_motor.setPosition(float("inf"))

left_motor.setVelocity(0.0)
right_motor.setVelocity(0.0)

# ==============================
# Ground Sensors
# ==============================
gs = []

for i in range(3):
    sensor = robot.getDevice("gs" + str(i))
    sensor.enable(timestep)
    gs.append(sensor)

# ==============================
# Wheel Encoders
# ==============================
left_encoder = robot.getDevice("left wheel sensor")
right_encoder = robot.getDevice("right wheel sensor")

left_encoder.enable(timestep)
right_encoder.enable(timestep)

# ==============================
# Line Following Settings
# ==============================
THRESHOLD = 530
BASE_SPEED = 2.0
TURN_SPEED = 1.0
SEARCH_SPEED = 1.0

# ==============================
# Distance Estimation Settings
# ==============================
WHEEL_RADIUS = 0.0205  # meters

previous_left = None
previous_right = None

traveled_distance = 0.0
# Initial left search for the first corner on this track.
last_direction = -1

print("Smart Line Following Started!")

# ==============================
# Main Loop
# ==============================
while robot.step(timestep) != -1:

    # Read Ground Sensors
    values = [sensor.getValue() for sensor in gs]

    # Read Wheel Encoders (radians)
    left_position = left_encoder.getValue()
    right_position = right_encoder.getValue()

    # Initialize Previous Positions
    if previous_left is None:
        previous_left = left_position
        previous_right = right_position

    # Calculate Angular Displacement
    delta_left = left_position - previous_left
    delta_right = right_position - previous_right

    # Convert Wheel Rotation to Meters
    left_distance = WHEEL_RADIUS * delta_left
    right_distance = WHEEL_RADIUS * delta_right

    # Estimate Robot Center Displacement
    step_distance = (left_distance + right_distance) / 2.0

    # Accumulate Traveled Distance
    traveled_distance += abs(step_distance)

    # Update Previous Encoder Positions
    previous_left = left_position
    previous_right = right_position

    # Print Sensor and Encoder Readings
    print(
        "GS0:", round(values[0], 2),
        "GS1:", round(values[1], 2),
        "GS2:", round(values[2], 2),
        "| Left Encoder:", round(left_position, 3),
        "| Right Encoder:", round(right_position, 3),
        "| Distance (m):", round(traveled_distance, 4)
    )

    # Detect Black Line
    left_black = values[0] < THRESHOLD
    center_black = values[1] < THRESHOLD
    right_black = values[2] < THRESHOLD

    # Line Following Logic
    if center_black:
        left_speed = BASE_SPEED
        right_speed = BASE_SPEED

    elif left_black:
        left_speed = TURN_SPEED
        right_speed = BASE_SPEED + TURN_SPEED
        last_direction = -1

    elif right_black:
        left_speed = BASE_SPEED + TURN_SPEED
        right_speed = TURN_SPEED
        last_direction = 1

    else:
        if last_direction == -1:
            left_speed = -SEARCH_SPEED
            right_speed = SEARCH_SPEED

        elif last_direction == 1:
            left_speed = SEARCH_SPEED
            right_speed = -SEARCH_SPEED

        else:
            left_speed = 0
            right_speed = 0

    # Apply Motor Speeds
    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)