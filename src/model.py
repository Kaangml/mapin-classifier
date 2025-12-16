"""
Model loader and inference utilities for Mapin Classifier
"""
import os
from pathlib import Path
from typing import Dict, List, Tuple
import torch
import torch.nn.functional as F
import timm
import numpy as np
from PIL import Image
from torchvision import transforms
from loguru import logger


class ModelInference:
    """Handle model loading and inference"""
    
    def __init__(
        self,
        model_name: str,
        checkpoint_path: str,
        class_mapping: Dict[int, str],
        device: str = "auto",
        resize: Tuple[int, int] = (256, 256),
        normalize_mean: List[float] = None,
        normalize_std: List[float] = None
    ):
        """
        Initialize model inference
        
        Args:
            model_name: Name of the timm model
            checkpoint_path: Path to model checkpoint
            class_mapping: Dictionary mapping class indices to labels
            device: Device to run inference on (auto, cuda, cpu)
            resize: Target image size for preprocessing
            normalize_mean: Mean values for normalization
            normalize_std: Std values for normalization
        """
        self.model_name = model_name
        self.checkpoint_path = Path(checkpoint_path)
        self.class_mapping = class_mapping
        self.num_classes = len(class_mapping)
        
        # Setup device
        if device == "auto":
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
        else:
            self.device = device
        
        logger.info(f"Using device: {self.device}")
        
        # Setup preprocessing
        normalize_mean = normalize_mean or [0.485, 0.456, 0.406]
        normalize_std = normalize_std or [0.229, 0.224, 0.225]
        
        self.transform = transforms.Compose([
            transforms.Resize(resize),
            transforms.ToTensor(),
            transforms.Normalize(mean=normalize_mean, std=normalize_std)
        ])
        
        # Load model
        self.model = self._load_model()
        logger.info(f"Model loaded successfully from {self.checkpoint_path}")
    
    def _load_model(self) -> torch.nn.Module:
        """Load model from checkpoint"""
        if not self.checkpoint_path.exists():
            raise FileNotFoundError(f"Model checkpoint not found: {self.checkpoint_path}")
        
        logger.info(f"Loading checkpoint from {self.checkpoint_path}")
        
        # Load checkpoint
        checkpoint = torch.load(self.checkpoint_path, map_location=self.device)
        
        # Get number of classes from checkpoint if available
        if 'model_state_dict' in checkpoint:
            state_dict = checkpoint['model_state_dict']
            # Try to infer num_classes from the final layer
            if 'head.fc.weight' in state_dict:
                num_classes_ckpt = state_dict['head.fc.weight'].shape[0]
                if num_classes_ckpt != self.num_classes:
                    logger.warning(
                        f"Checkpoint has {num_classes_ckpt} classes, "
                        f"but config specifies {self.num_classes}"
                    )
                    self.num_classes = num_classes_ckpt
        else:
            state_dict = checkpoint
        
        # Create model
        model = timm.create_model(
            self.model_name,
            pretrained=False,
            num_classes=self.num_classes
        )
        
        # Load weights
        model.load_state_dict(state_dict if 'model_state_dict' not in checkpoint else checkpoint['model_state_dict'], strict=True)
        model = model.to(self.device)
        model.eval()
        
        return model
    
    def preprocess_image(self, image_path: str) -> torch.Tensor:
        """
        Preprocess a single image
        
        Args:
            image_path: Path to image file
            
        Returns:
            Preprocessed image tensor
        """
        img = Image.open(image_path).convert("RGB")
        img_tensor = self.transform(img).unsqueeze(0)
        return img_tensor.to(self.device)
    
    def predict_single(self, image_path: str) -> Tuple[str, Dict[str, float], np.ndarray]:
        """
        Predict a single image
        
        Args:
            image_path: Path to image file
            
        Returns:
            Tuple of (predicted_label, probabilities_dict, probabilities_array)
        """
        img_tensor = self.preprocess_image(image_path)
        
        with torch.no_grad():
            logits = self.model(img_tensor)
            probs = F.softmax(logits, dim=1).cpu().numpy()[0]
        
        pred_idx = int(np.argmax(probs))
        pred_label = self.class_mapping.get(pred_idx, f"Class_{pred_idx}")
        
        probs_dict = {
            self.class_mapping.get(i, f"Class_{i}"): float(probs[i])
            for i in range(len(probs))
        }
        
        return pred_label, probs_dict, probs
    
    def predict_batch(self, image_paths: List[str]) -> Tuple[str, Dict[str, float], str]:
        """
        Predict multiple images and return averaged result
        
        Args:
            image_paths: List of paths to image files
            
        Returns:
            Tuple of (final_label, avg_probabilities_dict, individual_results_str)
        """
        if not image_paths:
            raise ValueError("No images provided for prediction")
        
        all_probs = []
        individual_results = []
        
        for img_path in image_paths:
            pred_label, _, probs = self.predict_single(img_path)
            all_probs.append(probs)
            
            img_name = os.path.basename(img_path)
            individual_results.append(f"{img_name} → {pred_label}")
            logger.debug(f"Predicted {img_name}: {pred_label}")
        
        # Average probabilities
        avg_probs = np.mean(all_probs, axis=0)
        final_idx = int(np.argmax(avg_probs))
        final_label = self.class_mapping.get(final_idx, f"Class_{final_idx}")
        
        avg_probs_dict = {
            self.class_mapping.get(i, f"Class_{i}"): float(avg_probs[i])
            for i in range(len(avg_probs))
        }
        
        individual_results_str = "\n".join(individual_results)
        
        logger.info(f"Final prediction: {final_label} (from {len(image_paths)} images)")
        
        return final_label, avg_probs_dict, individual_results_str
