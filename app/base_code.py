import pyrealsense2 as rs
import numpy as np
import cv2

pipe = rs.pipeline()  # Establish a pipeline
cfg = rs.config()  # Create a config and configure the pipeline to stream

cfg.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)  # Configure the pipeline to stream the depth stream
cfg.enable_stream(rs.stream.color, 640, 480, rs.format.bgr8, 30)  # Configure the pipeline to stream the color stream

pipe.start(cfg)  # Start the pipeline with the chosen configuration

try:
    while True:
        frames = pipe.wait_for_frames()  # Wait for the next set of frames from the camera
        depth_frame = frames.get_depth_frame()  # Get the depth frame
        color_frame = frames.get_color_frame()  # Get the color frame

        if not depth_frame or not color_frame:  # If there are no frames, continue to the next iteration
            continue

        depth_image = np.asanyarray(depth_frame.get_data())  # Convert the depth frame to a numpy array
        color_image = np.asanyarray(color_frame.get_data())  # Convert the color frame to a numpy array
        depth_cm = cv2.applyColorMap(
            cv2.convertScaleAbs(depth_image, alpha=0.1), cv2.COLORMAP_JET
        )  # Apply a color map to the depth image for better visualization

        cv2.imshow("Depth Image", depth_cm)  # Display the depth image
        cv2.imshow("Color Image", color_image)  # Display the color image

        if cv2.waitKey(1) & 0xFF == ord("q"):  # If the 'q' key is pressed, break the loop
            break
finally:
    pipe.stop()  # Stop the pipeline
    cv2.destroyAllWindows()  # Close all OpenCV windows
