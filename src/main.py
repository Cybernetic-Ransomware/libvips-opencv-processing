import io
import os
import time

import cv2
import numpy as np
import psutil
import pyvips
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from PIL import Image

app = FastAPI()
process = psutil.Process(os.getpid())


def measure_time_and_mem(func):
    def wrapper(*args, **kwargs):
        mem_before = process.memory_info().rss / (1024 * 1024)  # MB
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = (time.perf_counter() - start) * 1000  # ms
        mem_after = process.memory_info().rss / (1024 * 1024)  # MB
        mem_used = mem_after - mem_before
        return result, elapsed, mem_used
    return wrapper


# OpenCV
@measure_time_and_mem
def opencv_resize(img_bytes):
    arr = cv2.imdecode(
        np.frombuffer(img_bytes, np.uint8), cv2.IMREAD_UNCHANGED
    )
    return cv2.resize(arr, (arr.shape[1] // 2, arr.shape[0] // 2))

@measure_time_and_mem
def opencv_crop(img):
    h, w = img.shape[:2]
    return img[0:h//2, 0:w//2]


# Pillow
@measure_time_and_mem
def pillow_resize(img_bytes):
    img = Image.open(io.BytesIO(img_bytes))
    return img.resize((img.width // 2, img.height // 2))

@measure_time_and_mem
def pillow_crop(img):
    return img.crop((0, 0, img.width // 2, img.height // 2))


# pyvips
@measure_time_and_mem
def pyvips_resize(img_bytes):
    img = pyvips.Image.new_from_buffer(img_bytes, "")
    return img.resize(0.5)

@measure_time_and_mem
def pyvips_crop(img):
    return img.crop(0, 0, img.width // 2, img.height // 2)


@app.post("/process")
async def process_image(file: UploadFile = File(...)):  #noqa B008
    img_bytes = await file.read()

    results = {}

    # OpenCV
    opencv_resized, t1, m1 = opencv_resize(img_bytes)
    _, t2, m2 = opencv_crop(opencv_resized)
    results["opencv_resize_ms"] = t1
    results["opencv_resize_mem_mb"] = m1
    results["opencv_crop_ms"] = t2
    results["opencv_crop_mem_mb"] = m2

    # Pillow
    pillow_resized, t3, m3 = pillow_resize(img_bytes)
    _, t4, m4 = pillow_crop(pillow_resized)
    results["pillow_resize_ms"] = t3
    results["pillow_resize_mem_mb"] = m3
    results["pillow_crop_ms"] = t4
    results["pillow_crop_mem_mb"] = m4

    # pyvips
    pyvips_resized, t7, m7 = pyvips_resize(img_bytes)
    _, t8, m8 = pyvips_crop(pyvips_resized)
    results["pyvips_resize_ms"] = t7
    results["pyvips_resize_mem_mb"] = m7
    results["pyvips_crop_ms"] = t8
    results["pyvips_crop_mem_mb"] = m8

    return JSONResponse(results)
