"""
Mapin Image Classifier - Production Gradio Application
Professional deployment with proper error handling and logging
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

import gradio as gr
from loguru import logger
import os
import numpy as np

from config_loader import get_config
from model import ModelInference


class MapinClassifierApp:
    """Main application class for Mapin Classifier"""
    
    def __init__(self):
        """Initialize the application"""
        # Load configuration
        self.config = get_config()
        
        # Setup logging
        self._setup_logging()
        
        logger.info("Initializing Mapin Image Classifier...")
        
        # Load model
        self.model_inference = self._load_model()
        
        # Build Gradio interface
        self.interface = self._build_interface()
        
        logger.info("Application initialized successfully")
    
    def _setup_logging(self):
        """Configure logging"""
        log_config = self.config.get_logging_config()
        
        # Remove default handler
        logger.remove()
        
        # Add console handler
        logger.add(
            sys.stderr,
            level=log_config.get('level', 'INFO'),
            format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>"
        )
        
        # Add file handler if specified
        if log_file := log_config.get('log_file'):
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            logger.add(
                log_file,
                level=log_config.get('level', 'INFO'),
                rotation=log_config.get('rotation', '100 MB'),
                retention=log_config.get('retention', '30 days'),
                compression="zip"
            )
            logger.info(f"Logging to file: {log_file}")
    
    def _load_model(self) -> ModelInference:
        """Load the ML model"""
        try:
            model_config = self.config.get_model_config()
            preprocess_config = self.config.get_preprocessing_config()
            inference_config = self.config.get_inference_config()
            classes = self.config.get_classes()
            
            # Resolve checkpoint path
            checkpoint_path = Path(model_config['checkpoint_path'])
            if not checkpoint_path.is_absolute():
                checkpoint_path = Path(__file__).parent / checkpoint_path
            
            logger.info(f"Loading model: {model_config['name']}")
            logger.info(f"Checkpoint: {checkpoint_path}")
            
            model = ModelInference(
                model_name=model_config['name'],
                checkpoint_path=str(checkpoint_path),
                class_mapping=classes,
                device=inference_config.get('device', 'auto'),
                resize=tuple(preprocess_config['resize']),
                normalize_mean=preprocess_config['normalize']['mean'],
                normalize_std=preprocess_config['normalize']['std']
            )
            
            return model
            
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def predict(self, files):
        """
        Prediction function for Gradio interface
        
        Args:
            files: List of uploaded file paths or single file
            
        Returns:
            Tuple of (final_label, probabilities_dict, individual_results)
        """
        try:
            # Handle single file vs multiple files
            if files is None:
                return [], "No images uploaded", {}, []

            # Convert to list if single file
            if not isinstance(files, list):
                files = [files]

            logger.info(f"Processing {len(files)} image(s)")

            # Collect per-image predictions and probabilities
            probs_list = []
            gallery = []

            for f in files:
                gallery.append(f)
                _, _, probs_arr = self.model_inference.predict_single(f)
                probs_list.append(probs_arr)

            # Average probabilities across inputs
            avg_probs = np.mean(probs_list, axis=0)
            final_idx = int(np.argmax(avg_probs))
            final_label = self.model_inference.class_mapping.get(final_idx, f"Class_{final_idx}")
            avg_probs_dict = {
                self.model_inference.class_mapping.get(i, f"Class_{i}"): float(avg_probs[i])
                for i in range(len(avg_probs))
            }

            return gallery, final_label, avg_probs_dict
            
        except Exception as e:
            logger.error(f"Prediction error: {e}")
            return f"Error: {str(e)}", {}, "Failed to process images"
    
    def _build_interface(self) -> gr.Interface:
        """Build Gradio interface"""
        gradio_config = self.config.get_gradio_config()
        
        interface = gr.Interface(
            fn=self.predict,
            inputs=gr.File(
                file_types=["image"],
                type="filepath",
                label="Upload Images (Single or Multiple)",
                file_count="multiple"
            ),
            outputs=[
                gr.Gallery(label="Uploaded Images", columns=2),
                gr.Label(num_top_classes=1, label="Final Prediction (Averaged)"),
                gr.Label(num_top_classes=self.model_inference.num_classes, label="Average Probabilities")
            ],
            title=gradio_config.get('title', "Mapin AI Research Team"),
            description=gradio_config.get('description', 'Upload images for classification with preview'),
            examples=self._get_examples(gradio_config.get('examples_dir')),
            analytics_enabled=False
        )
        
        return interface
    
    def _get_examples(self, examples_dir):
        """Get example images if directory exists"""
        if not examples_dir:
            return None
        
        examples_path = Path(examples_dir)
        if not examples_path.exists():
            return None
        
        # Get image files
        image_files = []
        for ext in ['*.jpg', '*.jpeg', '*.png']:
            image_files.extend(examples_path.glob(ext))
        
        if not image_files:
            return None
        
        # Return paths as examples
        return [[str(f)] for f in sorted(image_files)[:5]]  # Max 5 examples
    
    def launch(self):
        """Launch the Gradio interface"""
        gradio_config = self.config.get_gradio_config()
        
        logger.info("Launching Gradio interface...")
        logger.info(f"Server: {gradio_config.get('server_name')}:{gradio_config.get('server_port')}")
        
        self.interface.launch(
            server_name=gradio_config.get('server_name', '0.0.0.0'),
            server_port=gradio_config.get('server_port', 7860),
            share=gradio_config.get('share', False),
            show_error=True
        )


def main():
    """Main entry point"""
    try:
        app = MapinClassifierApp()
        app.launch()
    except KeyboardInterrupt:
        logger.info("Application stopped by user")
    except Exception as e:
        logger.error(f"Application failed: {e}")
        raise


if __name__ == "__main__":
    main()
