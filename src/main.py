import cv2
import time
import pyautogui
import numpy as np
import mediapipe as mp
from pynput.mouse import Button, Controller


class HandyMouse:
    def __init__(self):
        self.double_click_start_time = None
        self.left_click_start_time = None
        self.right_click_start_time = None
        self.scroll_up_start_time = None
        self.scroll_down_start_time = None

        self.mouse = Controller()
        self.screen_width, self.screen_height = pyautogui.size()

        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(
            static_image_mode=False,
            model_complexity=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7,
            max_num_hands=1,
        )

    def calculate_angles_between_points(self, a, b, c):
        radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(
            a[1] - b[1], a[0] - b[0]
        )
        angle = np.abs(np.degrees(radians))
        return angle

    def calculate_distance_between_points(self, landmark_ist):
        if len(landmark_ist) < 2:
            return
        (x1, y1), (x2, y2) = landmark_ist[0], landmark_ist[1]
        L = np.hypot(x2 - x1, y2 - y1)
        return np.interp(L, [0, 1], [0, 1000])

    def get_index_finger_tip(self, processed):
        if processed.multi_hand_landmarks:
            index_finger_tip = processed.multi_hand_landmarks[0].landmark[
                self.mpHands.HandLandmark.INDEX_FINGER_TIP
            ]
            return index_finger_tip
        return None, None

    def move_pointer(self, index_finger_tip):
        if index_finger_tip is not None:
            x = int(index_finger_tip.x * self.screen_width)
            y = int(index_finger_tip.y / 2 * self.screen_height)
            pyautogui.moveTo(x, y)

    def is_left_click(self, landmark_list, thumb_index_dist):
        conditions_met = (
            self.calculate_angles_between_points(
                landmark_list[5], landmark_list[6], landmark_list[8]
            )
            < 50
            and self.calculate_angles_between_points(
                landmark_list[9], landmark_list[10], landmark_list[12]
            )
            > 90
            and thumb_index_dist > 50
        )

        if conditions_met:
            if self.left_click_start_time is None:
                self.left_click_start_time = time.time()
            elif time.time() - self.left_click_start_time >= 1:
                self.left_click_start_time = None
                return True
        else:
            self.left_click_start_time = None

        return False

    def is_right_click(self, landmark_list, thumb_index_dist):
        thumb_to_middle_dist = self.calculate_distance_between_points(
            [landmark_list[4], landmark_list[11]]
        )
        conditions_met = (
            self.calculate_angles_between_points(
                landmark_list[9], landmark_list[10], landmark_list[12]
            )
            < 50
            and self.calculate_angles_between_points(
                landmark_list[5], landmark_list[6], landmark_list[8]
            )
            > 90
            and thumb_index_dist > 50
            and thumb_to_middle_dist > 50
        )

        if conditions_met:
            if self.right_click_start_time is None:
                self.right_click_start_time = time.time()
            elif time.time() - self.right_click_start_time >= 1:
                self.right_click_start_time = None
                return True
        else:
            self.right_click_start_time = None

        return False

    def is_double_click(self, landmark_list, thumb_index_dist):
        conditions_met = (
            self.calculate_angles_between_points(
                landmark_list[5], landmark_list[6], landmark_list[8]
            )
            < 50
            and self.calculate_angles_between_points(
                landmark_list[9], landmark_list[10], landmark_list[12]
            )
            < 50
            and thumb_index_dist > 50
        )

        if conditions_met:
            if self.double_click_start_time is None:
                self.double_click_start_time = time.time()
            elif time.time() - self.double_click_start_time >= 1:
                self.double_click_start_time = None
                return True
        else:
            self.double_click_start_time = None

        return False

    def can_move_pointer(self, landmark_list):
        distance_thumb_tip_to_ring_tip = self.calculate_distance_between_points(
            [landmark_list[4], landmark_list[16]]
        )
        return (
            self.calculate_angles_between_points(
                landmark_list[5], landmark_list[6], landmark_list[8]
            )
            > 90
            and self.calculate_angles_between_points(
                landmark_list[9], landmark_list[10], landmark_list[12]
            )
            > 90
            and distance_thumb_tip_to_ring_tip < 100
        )

    def is_scroll_up(self, landmark_list):
        thumb_to_middle_dist = self.calculate_distance_between_points(
            [landmark_list[4], landmark_list[11]]
        )
        thumb_angle = self.calculate_angles_between_points(
            landmark_list[2], landmark_list[3], landmark_list[1]
        )

        conditions_met = (
            self.calculate_angles_between_points(
                landmark_list[5], landmark_list[6], landmark_list[8]
            )
            > 90
            and self.calculate_angles_between_points(
                landmark_list[9], landmark_list[10], landmark_list[12]
            )
            < 90
            and thumb_angle < 20
            and thumb_to_middle_dist < 140
        )

        if conditions_met:
            if self.scroll_up_start_time is None:
                self.scroll_up_start_time = time.time()
            elif time.time() - self.scroll_up_start_time >= 1:
                self.scroll_up_start_time = None
                return True
        else:
            self.scroll_up_start_time = None

        return False

    def is_scroll_down(self, landmark_list):
        thumb_to_index_dist = self.calculate_distance_between_points(
            [landmark_list[4], landmark_list[8]]
        )

        thumb_angle = self.calculate_angles_between_points(
            landmark_list[2], landmark_list[3], landmark_list[1]
        )

        middle_angle = self.calculate_angles_between_points(
            landmark_list[9], landmark_list[10], landmark_list[12]
        )

        conditions_met = (
            thumb_to_index_dist < 100 and thumb_angle < 12 and middle_angle < 12
        )

        if conditions_met:
            if self.scroll_down_start_time is None:
                self.scroll_down_start_time = time.time()
            elif time.time() - self.scroll_down_start_time >= 1:
                self.scroll_down_start_time = None
                return True
        else:
            self.scroll_down_start_time = None

        return False

    def detect_gesture(self, landmark_list, processed):
        if len(landmark_list) >= 21:
            index_finger_tip = self.get_index_finger_tip(processed)
            thumb_index_dist = self.calculate_distance_between_points(
                [landmark_list[4], landmark_list[5]]
            )

            if self.can_move_pointer(landmark_list):
                self.move_pointer(index_finger_tip)
            elif self.is_scroll_up(landmark_list):
                print("Scroll Up")
                pyautogui.scroll(1)
            elif self.is_scroll_down(landmark_list):
                print("Scroll Down")
                pyautogui.scroll(-1)
            elif self.is_double_click(landmark_list, thumb_index_dist):
                print("Double Click")
                pyautogui.doubleClick()
            elif self.is_left_click(landmark_list, thumb_index_dist):
                print("Left Click") 
                # pyautogui.leftClick is causing problems.
                self.mouse.press(Button.left)
                self.mouse.release(Button.left)
            elif self.is_right_click(landmark_list, thumb_index_dist):
                print("Right Click")
                # pyautogui.rightClick is causing problems.
                self.mouse.press(Button.right)
                self.mouse.release(Button.right)

    def run(self):
        draw = mp.solutions.drawing_utils
        cap = cv2.VideoCapture(0)

        try:
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    break
                frame = cv2.flip(frame, 1)
                frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                processed = self.hands.process(frameRGB)

                landmark_list = []
                if processed.multi_hand_landmarks:
                    hand_landmarks = processed.multi_hand_landmarks[0]
                    hand_connections = self.mpHands.HAND_CONNECTIONS
                    draw.draw_landmarks(frame, hand_landmarks, hand_connections)
                    for lm in hand_landmarks.landmark:
                        landmark_list.append((lm.x, lm.y))

                self.detect_gesture(landmark_list, processed)

                resized_frame = cv2.resize(frame, (640, int(640 / 16 * 9)))
                cv2.imshow("Frame", resized_frame)
                cv2.moveWindow("Frame", 0, 0)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    HandyMouse().run()
