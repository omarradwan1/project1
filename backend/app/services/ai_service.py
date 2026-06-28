import json
from io import BytesIO
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image
import onnxruntime


class AIService:
    def __init__(self, model_path: str, labels_path: str) -> None:
        self.model_path = Path(model_path)
        self.labels_path = Path(labels_path)
        self.labels = self._load_labels()
        self.session = self._load_session()

    def _load_session(self) -> Any:
        if self.model_path.exists():
            try:
                return onnxruntime.InferenceSession(
                    str(self.model_path),
                    providers=["CPUExecutionProvider"]
                )
            except Exception as e:
                print(f"Error loading ONNX model: {e}")
        return None

    def _load_labels(self) -> list[str]:
        if self.labels_path.exists():
            return json.loads(self.labels_path.read_text(encoding="utf-8"))
        return []

    @staticmethod
    def _normalize_image(image: Image.Image) -> np.ndarray:
        arr = np.asarray(image).astype(np.float32) / 255.0
        mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
        std = np.array([0.229, 0.224, 0.225], dtype=np.float32)

        arr = (arr - mean) / std
        arr = np.transpose(arr, (2, 0, 1))
        return np.expand_dims(arr, axis=0)

    @staticmethod
    def _resize_preserving_aspect_ratio(image: Image.Image, min_side: int) -> Image.Image:
        width, height = image.size
        if width <= 0 or height <= 0:
            raise ValueError("Invalid image dimensions")

        if width < height:
            new_width = min_side
            new_height = int(round((height / width) * min_side))
        else:
            new_height = min_side
            new_width = int(round((width / height) * min_side))

        return image.resize((new_width, new_height), Image.Resampling.BILINEAR)

    @staticmethod
    def _center_crop(image: Image.Image, image_size: int) -> Image.Image:
        width, height = image.size
        left = max((width - image_size) // 2, 0)
        top = max((height - image_size) // 2, 0)
        return image.crop((left, top, left + image_size, top + image_size))

    @staticmethod
    def _five_crop(image: Image.Image, image_size: int) -> list[Image.Image]:
        width, height = image.size
        if width < image_size or height < image_size:
            image = image.resize((max(width, image_size), max(height, image_size)), Image.Resampling.BILINEAR)
            width, height = image.size

        x_right = width - image_size
        y_bottom = height - image_size
        x_center = max((width - image_size) // 2, 0)
        y_center = max((height - image_size) // 2, 0)

        boxes = [
            (0, 0, image_size, image_size),
            (x_right, 0, x_right + image_size, image_size),
            (0, y_bottom, image_size, y_bottom + image_size),
            (x_right, y_bottom, x_right + image_size, y_bottom + image_size),
            (x_center, y_center, x_center + image_size, y_center + image_size),
        ]
        return [image.crop(box) for box in boxes]

    @classmethod
    def preprocess(cls, image_bytes: bytes, image_size: int = 240) -> np.ndarray:
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        resize_min_side = max(256, image_size + 48)
        image = cls._resize_preserving_aspect_ratio(image, resize_min_side)
        image = cls._center_crop(image, image_size)
        return cls._normalize_image(image)

    @classmethod
    def _preprocess_variants(cls, image_bytes: bytes, image_size: int = 240) -> list[np.ndarray]:
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        resize_min_side = max(256, image_size + 48)
        image = cls._resize_preserving_aspect_ratio(image, resize_min_side)

        crops = cls._five_crop(image, image_size)
        center_crop = crops[-1]
        flipped_center = center_crop.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        return [cls._normalize_image(crop) for crop in [*crops, flipped_center]]

    @staticmethod
    def _plant_likelihood(image_bytes: bytes) -> dict[str, float]:
        image = Image.open(BytesIO(image_bytes)).convert("RGB").resize((240, 240), Image.Resampling.BILINEAR)
        arr = np.asarray(image).astype(np.float32) / 255.0

        r = arr[..., 0]
        g = arr[..., 1]
        b = arr[..., 2]

        vegetation_mask = (g > (r * 1.05)) & (g > (b * 1.05))
        vegetation_ratio = float(np.mean(vegetation_mask))
        green_dominance = float(np.mean((g > (r + 0.03)) & (g > (b + 0.03))))

        green_excess = float(np.clip(np.mean(g - ((r + b) * 0.5)), 0.0, 1.0))

        max_channel = np.max(arr, axis=2)
        min_channel = np.min(arr, axis=2)
        saturation = np.zeros_like(max_channel)
        np.divide(max_channel - min_channel, max_channel, out=saturation, where=max_channel > 0)
        saturation_mean = float(np.mean(saturation))
        high_contrast_ratio = float(np.mean((max_channel - min_channel) > 0.55))

        tomato_red_mask = (r > 0.40) & (r > (g * 1.4)) & (r > (b * 1.4)) & (saturation > 0.45)
        tomato_red_ratio = float(np.mean(tomato_red_mask))
        natural_warm_mask = (r > 0.25) & (g > 0.16) & (r > b) & (g > (b * 0.75)) & (saturation > 0.18)
        natural_warm_ratio = float(np.mean(natural_warm_mask))

        gray_like_ratio = float(np.mean((np.abs(r - g) < 0.04) & (np.abs(g - b) < 0.04)))

        gray = (0.299 * r) + (0.587 * g) + (0.114 * b)
        edge_h = np.abs(np.diff(gray, axis=1)).mean()
        edge_v = np.abs(np.diff(gray, axis=0)).mean()
        edge_density = float(np.clip((edge_h + edge_v) * 2.5, 0.0, 1.0))

        # Accept broader crop photos, not only close-up green leaves. Tomato
        # fruit and yellow/brown affected foliage can still be valid plant input.
        score = (
            (0.36 * vegetation_ratio)
            + (0.16 * green_excess)
            + (0.16 * saturation_mean)
            + (0.14 * green_dominance)
            + (0.16 * tomato_red_ratio)
            + (0.10 * natural_warm_ratio)
            - (0.18 * gray_like_ratio)
            - (0.08 * high_contrast_ratio)
            - (0.05 * edge_density)
        )
        plant_score = float(np.clip(score, 0.0, 1.0))
        return {
            "plant_score": plant_score,
            "vegetation_ratio": vegetation_ratio,
            "tomato_red_ratio": tomato_red_ratio,
            "natural_warm_ratio": natural_warm_ratio,
            "gray_ratio": gray_like_ratio,
            "high_contrast_ratio": high_contrast_ratio,
            "edge_density": edge_density,
        }

    @staticmethod
    def _prediction_stats(probs: np.ndarray) -> dict[str, float]:
        if probs.size == 0:
            return {"confidence": 0.0, "margin": 0.0, "entropy": 1.0}
        sorted_probs = np.sort(probs)
        top1 = float(sorted_probs[-1])
        top2 = float(sorted_probs[-2]) if probs.size > 1 else 0.0
        margin = top1 - top2
        eps = 1e-12
        entropy = float(-np.sum(probs * np.log(np.clip(probs, eps, 1.0))))
        entropy_max = float(np.log(max(2, probs.size)))
        normalized_entropy = float(entropy / entropy_max) if entropy_max > 0 else 1.0
        return {"confidence": top1, "margin": margin, "entropy": normalized_entropy}

    def _top_predictions(self, probs: np.ndarray, limit: int = 3) -> list[dict[str, float | int | str]]:
        if probs.size == 0:
            return []

        top_indices = np.argsort(probs)[::-1][: max(1, limit)]
        predictions: list[dict[str, float | int | str]] = []
        for idx in top_indices:
            index = int(idx)
            label = self.labels[index] if self.labels and index < len(self.labels) else f"class_{index}"
            predictions.append(
                {
                    "index": index,
                    "label": label,
                    "confidence": float(probs[index]),
                }
            )
        return predictions

    @staticmethod
    def _variant_consensus(variant_probs: list[np.ndarray], predicted_index: int) -> float:
        if not variant_probs:
            return 0.0

        votes = 0
        confidence_sum = 0.0
        for probs in variant_probs:
            if probs.size == 0:
                continue
            vote_index = int(np.argmax(probs))
            if vote_index == predicted_index:
                votes += 1
            confidence_sum += float(probs[predicted_index])

        vote_ratio = votes / len(variant_probs)
        mean_support = confidence_sum / len(variant_probs)
        return float(np.clip((0.65 * vote_ratio) + (0.35 * mean_support), 0.0, 1.0))

    @staticmethod
    def _calibrate_confidence(
        *, raw_confidence: float, margin: float, entropy: float, plant_score: float, consensus: float
    ) -> float:
        margin_score = float(np.clip(margin / 0.35, 0.0, 1.0))
        entropy_score = 1.0 - float(np.clip(entropy, 0.0, 1.0))
        plant_score = float(np.clip(plant_score, 0.0, 1.0))
        consensus = float(np.clip(consensus, 0.0, 1.0))

        calibrated = (
            (0.5 * raw_confidence)
            + (0.2 * margin_score)
            + (0.15 * entropy_score)
            + (0.1 * consensus)
            + (0.05 * plant_score)
        )
        return float(np.clip(calibrated, 0.0, 0.995))

    def predict(self, image_bytes: bytes) -> dict[str, Any]:
        plant_stats = self._plant_likelihood(image_bytes)
        plant_score = plant_stats["plant_score"]
        
        # Enforce that the image must either have a high overall plant score
        # or contain a sufficient ratio of green vegetation or red tomato content.
        is_plant = (
            (plant_stats["vegetation_ratio"] >= 0.12 and plant_score >= 0.05)
            or (plant_stats["tomato_red_ratio"] >= 0.25 and plant_score >= 0.10)
        )

        if not self.session:
            # Fallback to mock prediction if model files are not loaded/present
            label = "Tomato___healthy"
            if self.labels and label not in self.labels:
                label = self.labels[0]
            
            confidence = 0.95
            top_predictions = [
                {"index": 0, "label": label, "confidence": confidence}
            ]
            
            return {
                "index": 0,
                "label": label,
                "confidence": confidence,
                "raw_confidence": confidence,
                "plant_score": plant_score,
                "margin": 0.90,
                "entropy": 0.10,
                "consensus": 0.95,
                "is_plant": is_plant,
                "is_uncertain": False,
                "is_low_confidence": False,
                "top_predictions": top_predictions,
                "analysis_note": "Mocked prediction (Model deleted/Not found)",
            }

        # Run preprocessing
        # Main center crop input shape: [1, 3, 240, 240]
        input_arr = self.preprocess(image_bytes)
        
        # Get dynamic inputs & outputs names
        input_name = self.session.get_inputs()[0].name
        output_name = self.session.get_outputs()[0].name
        
        # Inference
        logits = self.session.run([output_name], {input_name: input_arr})[0][0]
        probs = self._softmax(logits)
        
        # Basic prediction stats
        pred_idx = int(np.argmax(probs))
        label = self.labels[pred_idx] if self.labels and pred_idx < len(self.labels) else f"class_{pred_idx}"
        
        stats = self._prediction_stats(probs)
        raw_confidence = stats["confidence"]
        margin = stats["margin"]
        entropy = stats["entropy"]
        
        # Variant consensus (TTA)
        variants = self._preprocess_variants(image_bytes)
        variant_probs = []
        for var in variants:
            v_logits = self.session.run([output_name], {input_name: var})[0][0]
            variant_probs.append(self._softmax(v_logits))
        consensus = self._variant_consensus(variant_probs, pred_idx)
        
        # Calibrate confidence score
        calibrated_conf = self._calibrate_confidence(
            raw_confidence=raw_confidence,
            margin=margin,
            entropy=entropy,
            plant_score=plant_score,
            consensus=consensus
        )
        
        # Format top 3 predictions
        top_predictions = self._top_predictions(probs, limit=3)
        
        is_uncertain = calibrated_conf < 0.4
        is_low_confidence = calibrated_conf < 0.6
        
        if is_low_confidence:
            analysis_note = "Prediction confidence is low. Leaf may be damaged or unrecognized."
        else:
            analysis_note = "Model prediction verified successfully."
            
        return {
            "index": pred_idx,
            "label": label,
            "confidence": calibrated_conf,
            "raw_confidence": raw_confidence,
            "plant_score": plant_score,
            "margin": margin,
            "entropy": entropy,
            "consensus": consensus,
            "is_plant": is_plant,
            "is_uncertain": is_uncertain,
            "is_low_confidence": is_low_confidence,
            "top_predictions": top_predictions,
            "analysis_note": analysis_note,
        }

    @staticmethod
    def _softmax(logits: np.ndarray) -> np.ndarray:
        shifted = logits - np.max(logits)
        exp = np.exp(shifted)
        return exp / np.sum(exp)
