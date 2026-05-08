# RealSense Examples

This repository contains examples of using the Intel RealSense cameras (specifically the D400 series) with Python. The examples cover a wide range of applications, including depth sensing, object detection, and augmented reality.

## What is RealSense?

## Installation

## Dependencies

### pyrealsense2

> The `pyrealsense2` library is the official Python wrapper for the Intel RealSense SDK. It provides access to the camera's features and allows you to capture depth and color data. Key pyrealsense2 Class Types:
- **Pipeline** (`rs.pipeline`): Top-level API for streaming, enabling easy start/stop of camera sensors and frame retrieval (wait_for_frames).
- **Config** (`rs.config`): Allows customization of the pipeline, such as enabling specific streams (depth, color, IR), setting resolution, and frame rates.
- **Frameset** (`rs.frame` / `rs.frameset`): A container that holds all frames from a single synchronized camera capture.
- **Device** (`rs.device`): Represents the physical camera unit and provides access to its sensors and options (e.g., gain, exposure).
- **Sensor** (`rs.sensor`): Controls individual components (depth sensor, RGB sensor) within the camera.
- **Align** (`rs.align`): Used to align depth frames to color frames (or vice-versa) for 3D visualization.
- **Pointcloud** (`rs.pointcloud`): Generates 3D point cloud data from depth frames.

