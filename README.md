# ME495 Embedded Systems Homework 3
Author: Aravind Ramaswami

This package creates a differentia drive robot and models in it gazebo. The robot will move forwards 
and backwards along a straight line, flipping over itself to change direction. The dimensions of the 
robot are set in config/physicals.yaml. The world is defined in worlds/ddrive.world.sdf and new objects
can be added if neccessary.

## Quickstart
1. Use `ros2 launch diff_drive ddrive.launch.xml` to start rviz, gazebo, and the code to flip the robot.
2. Here is a video of the robot driving and flipping over several times
   
[Flip.webm](https://github.com/user-attachments/assets/afc53148-47a1-4e39-a9b3-6d110defbeaf)
