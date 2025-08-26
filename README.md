# HandyMouse

**HandyMouse** is a project that uses OpenCV to create a virtual mouse that can detect hand gestures and movements. This project aims to provide a comfortable alternative to traditional mice, especially for users who spend a lot of time on research and reading. The goal is to allow users to control their computer using hand gestures detected by their laptop camera.

## Why HandyMouse?

While traditional mice are essential for designers and gamers who require precision, HandyMouse focuses on comfort over technical specifications. This virtual mouse is designed for users who prioritize comfort and ease of use over exact precision.

## Project Goals

The initial goal was to create a virtual mouse that could be controlled by placing the hand on a mousepad and positioning the camera at the front-top. The first attemt was like below:</br>
<img src="./assets/__initial-goal.png" width="300" alt="Description of the image"></br>

This setup aimed to mimic the feel of a traditional mouse. However, detecting gestures in this setup proved challenging due to the need for complex mathematical calculations. Machine learning could potentially improve this approach by using a dataset of hand-mouse positions.

The current solution is a fallback but still serves the primary purpose of allowing users to scroll and navigate , not-initally comfortably but open to it, without reaching for a physical mouse. Although the scroll speed is slow and applying gestures is not entirely comfortable, this project serves as a starting point for further improvements.

## Features

- Hand gesture detection using OpenCV and MediaPipe
- Virtual mouse control using hand movements
- Scroll up and down using hand gestures
- Left-click, right-click, and double-click detection

## Requirements

- Python 3.x
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy
- pynput

## Usage

Run the `main.py` script to start the virtual mouse:

## How It Works

The `HandyMouse` class in `main.py` handles the main functionality of the virtual mouse. It uses OpenCV to capture video from the laptop camera and MediaPipe to detect hand landmarks. Various methods in the class calculate angles and distances between hand landmarks to detect gestures such as scrolling, clicking, and moving the pointer.
If a gesture is being applied for 1 second, then the corresponding action will trigger. For example: If you hold your hand in scroll-up position for 1 second then the page will scroll up.

### Gestures:

**1. Move Mouse** </br>
<img src="./assets/01-move-mouse.png" width="300" alt="Description of the image">
</br></br>

**2. Hold Mouse** </br>
<img src="./assets/02-hold-mouse.png" width="300" alt="Description of the image">
</br></br>

**3. Right Click** </br>
<img src="./assets/03-right-click.png" width="300" alt="Description of the image">
</br></br>

**4. Left Click** </br>
<img src="./assets/04-left-click.png" width="300" alt="Description of the image">
</br></br>

**5. Double Click** </br>
<img src="./assets/05-double-click.png" width="300" alt="Description of the image">
</br></br>

**6. Scroll Down** </br>
<img src="./assets/06-scroll-down.png" width="300" alt="Description of the image">
</br></br>

**6. Scroll Up** </br>
<img src="./assets/07-scroll-up.png" width="300" alt="Description of the image">
</br></br>

### Key Methods

- `calculate_angles_between_points(a, b, c)`: Calculates the angle between three points.
- `calculate_distance_between_points(landmark_list)`: Calculates the distance between two points.
- `get_index_finger_tip(processed)`: Retrieves the index finger tip position.
- `move_pointer(index_finger_tip)`: Moves the mouse pointer based on the index finger tip position.
- `is_left_click(landmark_list, thumb_index_dist)`: Detects a left-click gesture.
- `is_right_click(landmark_list, thumb_index_dist)`: Detects a right-click gesture.
- `is_double_click(landmark_list, thumb_index_dist)`: Detects a double-click gesture.
- `can_move_pointer(landmark_list)`: Checks if the pointer can be moved.
- `is_scroll_up(landmark_list)`: Detects a scroll-up gesture.
- `is_scroll_down(landmark_list)`: Detects a scroll-down gesture.
- `detect_gesture(landmark_list, processed)`: Detects and performs the appropriate gesture based on hand landmarks.
- `run()`: Captures video, processes hand landmarks, and detects gestures in a loop.

## Future Improvements

- Position the camera to top-front </br>
  <img src="./assets/__initial-goal.png" width="300" alt="Description of the image"></br>
- Improve gesture detection accuracy using machine learning.
- Increase scroll speed and gesture comfort.
- Add more gestures and functionalities.

## Conclusion

**HandyMouse** is a starting point for creating a comfortable virtual mouse controlled by hand gestures. While the current solution has limitations, it provides a foundation for further development and improvements.
