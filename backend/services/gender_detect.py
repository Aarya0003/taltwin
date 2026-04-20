"""
Gender detection service using OpenCV + Caffe-based models.
Models are downloaded automatically on first use (~50MB total).

Returns "Man" or "Woman" given a face image path.
"""
import os
import logging
import urllib.request
from pathlib import Path
import cv2
import numpy as np

logger = logging.getLogger(__name__)

MODELS_DIR = Path(__file__).parent.parent / "assets" / "models" / "gender"

# Caffe face detector
FACE_PROTO_URL = "https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt"
FACE_MODEL_URL = "https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel"

# Gender classifier (GenderNet)
GENDER_PROTO_URL = "https://raw.githubusercontent.com/GilLevi/AgeGenderDeepLearning/master/gender_net_definitions/deploy.prototxt"
GENDER_MODEL_URL = "https://github.com/GilLevi/AgeGenderDeepLearning/raw/master/models/gender_net.caffemodel"

GENDER_LIST = ["Woman", "Man"]
MODEL_MEAN_VALUES = (78.4263377603, 87.7689143744, 114.895847746)

# Cached nets
_face_net = None
_gender_net = None


def _download(url: str, dest: Path) -> None:
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    logger.info(f"Downloading {dest.name} ...")
    try:
        urllib.request.urlretrieve(url, str(dest))
        logger.info(f"Downloaded {dest.name}")
    except Exception as e:
        raise RuntimeError(f"Failed to download {url}: {e}")


def _load_nets():
    global _face_net, _gender_net

    face_proto = MODELS_DIR / "deploy.prototxt"
    face_model = MODELS_DIR / "res10_300x300_ssd_iter_140000.caffemodel"
    gender_proto = MODELS_DIR / "gender_deploy.prototxt"
    gender_model = MODELS_DIR / "gender_net.caffemodel"

    _download(FACE_PROTO_URL, face_proto)
    _download(FACE_MODEL_URL, face_model)
    _download(GENDER_PROTO_URL, gender_proto)
    _download(GENDER_MODEL_URL, gender_model)

    _face_net = cv2.dnn.readNet(str(face_model), str(face_proto))
    _gender_net = cv2.dnn.readNet(str(gender_model), str(gender_proto))
    logger.info("Face + gender models loaded.")


def detect_gender(image_path: str) -> str:
    """
    Detect gender from a face image.

    Args:
        image_path: Path to the image file.

    Returns:
        "Man" or "Woman". Falls back to "Man" if no face is detected.

    Raises:
        FileNotFoundError: If image does not exist.
        RuntimeError: If model loading fails.
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    global _face_net, _gender_net
    if _face_net is None or _gender_net is None:
        _load_nets()

    img = cv2.imread(image_path)
    if img is None:
        raise RuntimeError(f"Could not read image: {image_path}")

    h, w = img.shape[:2]

    # Detect faces
    blob = cv2.dnn.blobFromImage(img, 1.0, (300, 300), MODEL_MEAN_VALUES, swapRB=False)
    _face_net.setInput(blob)
    detections = _face_net.forward()

    best_face = None
    best_conf = 0.0

    for i in range(detections.shape[2]):
        conf = float(detections[0, 0, i, 2])
        if conf > best_conf and conf > 0.5:
            best_conf = conf
            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            best_face = box.astype(int)

    if best_face is None:
        logger.warning("No face detected — defaulting to 'Man'.")
        return "Man"

    x1, y1, x2, y2 = best_face
    # Add padding around face crop
    pad = 20
    x1, y1 = max(0, x1 - pad), max(0, y1 - pad)
    x2, y2 = min(w, x2 + pad), min(h, y2 + pad)
    face_crop = img[y1:y2, x1:x2]

    if face_crop.size == 0:
        logger.warning("Empty face crop — defaulting to 'Man'.")
        return "Man"

    # Predict gender
    face_blob = cv2.dnn.blobFromImage(
        face_crop, 1.0, (227, 227), MODEL_MEAN_VALUES, swapRB=False
    )
    _gender_net.setInput(face_blob)
    preds = _gender_net.forward()
    
    # Log both predictions for debugging
    woman_conf = float(preds[0][0])
    man_conf = float(preds[0][1])
    logger.info(f"Gender predictions - Woman: {woman_conf:.3f}, Man: {man_conf:.3f}")
    
    gender_idx = preds[0].argmax()
    gender = GENDER_LIST[gender_idx]
    confidence = float(preds[0][gender_idx])

    logger.info(f"Detected gender: {gender} (confidence: {confidence:.2f})")
    return gender
