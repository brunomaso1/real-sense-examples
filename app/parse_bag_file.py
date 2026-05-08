# TODO: Analizar este código.
import pyrealsense2 as rs
import numpy as np
import cv2
import os

# Configuración de rutas
bag_path = "tu_grabacion.bag"
output_folder = "dataset_poda"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Configurar pipeline
pipeline = rs.pipeline()
config = rs.config()
rs.config.enable_device_from_file(config, bag_path)

# IMPORTANTE: Configurar la alineación
# Queremos que la profundidad coincida perfectamente con la imagen RGB
align_to = rs.stream.color
align = rs.align(align_to)

profile = pipeline.start(config)
playback = profile.get_device().as_playback()
playback.set_real_time(False)  # Procesar lo más rápido posible, no en tiempo real

frame_count = 0

try:
    while True:
        frames = pipeline.wait_for_frames()

        # Alinear frames
        aligned_frames = align.process(frames)
        aligned_depth_frame = aligned_frames.get_depth_frame()
        color_frame = aligned_frames.get_color_frame()

        if not aligned_depth_frame or not color_frame:
            continue

        # Convertir a arrays
        color_image = np.asanyarray(color_frame.get_data())
        depth_image = np.asanyarray(aligned_depth_frame.get_data())

        # Guardar RGB (OpenCV usa BGR por defecto)
        cv2.imwrite(f"{output_folder}/frame_{frame_count:04d}_rgb.jpg", color_image)

        # Guardar Profundidad (Como PNG de 16 bits para mantener los milímetros exactos)
        cv2.imwrite(f"{output_folder}/frame_{frame_count:04d}_depth.png", depth_image)

        frame_count += 1
        print(f"Procesado frame: {frame_count}", end="\r")

except RuntimeError:
    # El SDK lanza una excepción cuando el .bag se termina
    print("\nProcesamiento finalizado.")

finally:
    pipeline.stop()
