"""
Configuration loader for Mapin Classifier
Handles YAML config and environment variable overrides
"""
import os
from pathlib import Path
from typing import Any, Dict
import yaml
from dotenv import load_dotenv


class Config:
    """Application configuration manager"""
    
    def __init__(self, config_path: str = "config/config.yaml"):
        self.base_dir = Path(__file__).parent.parent
        self.config_path = self.base_dir / config_path
        
        # Load environment variables
        load_dotenv(self.base_dir / ".env")
        
        # Load YAML config
        self.config = self._load_yaml()
        
        # Apply environment variable overrides
        self._apply_env_overrides()
    
    def _load_yaml(self) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def _apply_env_overrides(self):
        """Override config values with environment variables if present"""
        # Model checkpoint override
        if checkpoint := os.getenv("MODEL_CHECKPOINT_PATH"):
            self.config['model']['checkpoint_path'] = checkpoint
        
        # Device override
        if device := os.getenv("DEVICE"):
            self.config['inference']['device'] = device
        
        # Gradio settings
        if server_name := os.getenv("GRADIO_SERVER_NAME"):
            self.config['gradio']['server_name'] = server_name
        
        if server_port := os.getenv("GRADIO_SERVER_PORT"):
            self.config['gradio']['server_port'] = int(server_port)
        
        if share := os.getenv("GRADIO_SHARE"):
            self.config['gradio']['share'] = share.lower() == 'true'
        
        # Logging
        if log_level := os.getenv("LOG_LEVEL"):
            self.config['logging']['level'] = log_level
        
        if log_file := os.getenv("LOG_FILE"):
            self.config['logging']['log_file'] = log_file
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get config value by dot notation (e.g., 'model.name')"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
            
            if value is None:
                return default
        
        return value
    
    def get_model_config(self) -> Dict[str, Any]:
        """Get model configuration"""
        return self.config.get('model', {})
    
    def get_classes(self) -> Dict[int, str]:
        """Get class mapping"""
        classes = self.config.get('classes', {})
        # Convert string keys to int
        return {int(k): v for k, v in classes.items()}
    
    def get_preprocessing_config(self) -> Dict[str, Any]:
        """Get preprocessing configuration"""
        return self.config.get('preprocessing', {})
    
    def get_inference_config(self) -> Dict[str, Any]:
        """Get inference configuration"""
        return self.config.get('inference', {})
    
    def get_gradio_config(self) -> Dict[str, Any]:
        """Get Gradio interface configuration"""
        return self.config.get('gradio', {})
    
    def get_logging_config(self) -> Dict[str, Any]:
        """Get logging configuration"""
        return self.config.get('logging', {})


# Singleton instance
_config_instance = None

def get_config(config_path: str = "config/config.yaml") -> Config:
    """Get configuration singleton instance"""
    global _config_instance
    if _config_instance is None:
        _config_instance = Config(config_path)
    return _config_instance
