import importlib.util
for name in ["PIL", "cv2", "imageio", "imageio_ffmpeg", "numpy"]:
    print(name, bool(importlib.util.find_spec(name)))