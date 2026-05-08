import pyrealsense2 as rs
import numpy as np
import cv2

pipe = rs.pipeline()  # Establish a pipeline
cfg = rs.config()  # Create a conf and configure the pipeline to stream

# Cambia 'tu_archivo.bag' por la ruta de tu grabación
rs.conf.enable_device_from_file(cfg, "tu_archivo.bag")

# Iniciar el streaming
pipe.start(cfg)

try:
    while True:
        # Esperar a que lleguen los frames (color y profundidad)
        frames = pipe.wait_for_frames()

        depth_frame = frames.get_depth_frame()
        color_frame = frames.get_color_frame()

        if not depth_frame or not color_frame:
            continue

        # Convertir imágenes a arrays de numpy
        depth_image = np.asanyarray(depth_frame.get_data())
        color_image = np.asanyarray(color_frame.get_data())

        # Aplicar un colormap a la imagen de profundidad para que sea visible en OpenCV
        depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_image, alpha=0.03), cv2.COLORMAP_JET)

        # Mostrar las imágenes
        images = np.hstack((color_image, depth_colormap))
        cv2.imshow("RealSense - Color y Profundidad", images)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    pipe.stop()
    cv2.destroyAllWindows()
