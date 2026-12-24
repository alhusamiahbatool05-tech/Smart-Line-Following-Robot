Open worlds/smart_line_following.wbt in Webots R2025a with Python configured. Run in real time. The robot follows the black track continuously. The initial search is left for this starting direction. Testing/Simulation_Test_Log.txt is the original preliminary log. See the validation report for the separate recovery test and AI disclosure.

CONTROLLER AND DISTANCE ESTIMATION

The E-puck robot uses three ground sensors to detect and follow the black track autonomously.

Wheel encoder readings are converted from radians to meters using a wheel radius of 0.0205 m. The robot's traveled distance is estimated by accumulating the absolute average displacement of both wheels.

SIMULATION VALIDATION

- Ground sensor testing: Passed.
- Wheel encoder testing: Passed.
- Motor control testing: Passed.
- Autonomous line following: Passed.
- Full lap completion: Passed.
- Continuous movement: Passed.

Preliminary distance estimation test:

- Reference displacement: 0.2033 m.
- Estimated distance: 0.2085 m.
- Absolute error: 0.0052 m.
- Percentage error: 2.56%.

Further validation is planned using a full-meter distance test and repeated measurements.

Technical implementation and preliminary validation: Norsan Alshamaylh.
