# Mapin Image Classifier 🖼️

Professional Swin Transformer V2 image classification system with Gradio web interface. Production-ready deployment with proper configuration management, logging, and Docker support.

## 🌟 Features

- **State-of-the-art Model**: Swin Transformer V2 architecture via timm
- **Web Interface**: Beautiful Gradio UI for easy inference
- **Batch Processing**: Support for single or multiple image classification
- **Production Ready**: Proper error handling, logging, and configuration
- **Fast Setup**: Optional `uv` support for lightning-fast package installation
- **Docker Support**: Easy containerized deployment
- **Flexible Configuration**: YAML-based config with environment variable overrides

## 📋 Requirements

- Python 3.9 or higher
- CUDA-capable GPU (optional, will use CPU if unavailable)
- ~2GB disk space for dependencies
- ~1GB RAM (4GB recommended for GPU inference)

## 🚀 Quick Start

### 1. Installation

#### Option A: Using the Install Script (Recommended)

```bash
cd mapin-classifier
chmod +x scripts/*.sh
./scripts/install.sh
```

The script will:
- Detect and use `uv` if available (much faster!)
- Create virtual environment
- Install all dependencies
- Copy model checkpoint if available
- Set up configuration files

#### Option B: Manual Installation

```bash
cd mapin-classifier
python3 -m venv venv
source venv/bin/activate

# Using pip (standard)
pip install -r requirements.txt

# OR using uv (recommended for speed)
# Install uv first: curl -LsSf https://astral.sh/uv/install.sh | sh
uv pip install -r requirements.txt
```

### 2. Setup Model

Place your trained model checkpoint:

```bash
# Copy your model file
cp /path/to/best_model.pth models/best_model.pth
```

Or update the path in `config/config.yaml`:

```yaml
model:
  checkpoint_path: "./models/best_model.pth"
```

### 3. Configure (Optional)

Review and adjust settings in `config/config.yaml`:

- Model configuration
- Class labels
- Server settings (port, host)
- Preprocessing parameters

Or set environment variables in `.env` file:

```bash
cp .env.example .env
# Edit .env with your preferred settings
```

### 4. Run the Application

```bash
# Using the run script
./scripts/run.sh

# Or manually
source venv/bin/activate
python app.py
```

Access the web interface at: `http://localhost:7860`

## 🐳 Docker Deployment

### Build and Run with Docker Compose

```bash
# Make sure model file is in models/
cp /path/to/best_model.pth models/

# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Manual Docker Build

```bash
# Build image
docker build -t mapin-classifier .

# Run container
docker run -d \
  -p 7860:7860 \
  -v $(pwd)/models:/app/models:ro \
  -v $(pwd)/logs:/app/logs \
  --name mapin-classifier \
  mapin-classifier
```

## 📁 Project Structure

```
mapin-classifier/
├── app.py                      # Main application entry point
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Modern Python project config (uv compatible)
├── Dockerfile                 # Docker image definition
├── docker-compose.yml         # Docker Compose configuration
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
│
├── src/                       # Source code
│   ├── config_loader.py       # Configuration management
│   └── model.py               # Model loading and inference
│
├── config/                    # Configuration files
│   └── config.yaml            # Main configuration
│
├── scripts/                   # Utility scripts
│   ├── install.sh             # Installation script
│   └── run.sh                 # Run script
│
├── models/                    # Model checkpoints
│   └── best_model.pth         # Your trained model (you provide this)
│
└── logs/                      # Application logs
    └── app.log                # Main application log
```

## ⚙️ Configuration

### config/config.yaml

Main configuration file for all settings:

```yaml
model:
  name: "swinv2_tiny_window8_256"
  checkpoint_path: "./models/best_model.pth"
  num_classes: 4

classes:
  0: "A"
  1: "B"
  2: "C"
  3: "D"

gradio:
  server_name: "0.0.0.0"
  server_port: 7860
  share: false  # Set true for public URL

inference:
  device: "auto"  # auto, cuda, cpu
```

### Environment Variables

Override config via `.env` file:

```bash
MODEL_CHECKPOINT_PATH=./models/best_model.pth
DEVICE=cuda
GRADIO_SERVER_PORT=7860
LOG_LEVEL=INFO
```

## 🎯 Usage Examples

### Web Interface

1. Open browser to `http://localhost:7860`
2. Upload one or multiple images
3. Click "Submit"
4. View predictions and probabilities

### Python API

```python
from src.config_loader import get_config
from src.model import ModelInference

# Load configuration
config = get_config()

# Initialize model
model = ModelInference(
    model_name="swinv2_tiny_window8_256",
    checkpoint_path="./models/best_model.pth",
    class_mapping={0: "A", 1: "B", 2: "C", 3: "D"}
)

# Single prediction
label, probs, _ = model.predict_single("path/to/image.jpg")
print(f"Prediction: {label}")
print(f"Probabilities: {probs}")

# Batch prediction
images = ["img1.jpg", "img2.jpg", "img3.jpg"]
final_label, avg_probs, details = model.predict_batch(images)
print(f"Final: {final_label}")
print(f"Average Probabilities: {avg_probs}")
```

## 🔧 Troubleshooting

### Model Not Found

```bash
# Ensure model file exists
ls -lh models/best_model.pth

# Check config path
cat config/config.yaml | grep checkpoint_path
```

### CUDA Out of Memory

Edit `config/config.yaml`:

```yaml
inference:
  device: "cpu"  # Force CPU mode
```

### Port Already in Use

Change port in `config/config.yaml` or `.env`:

```yaml
gradio:
  server_port: 8080  # Use different port
```

### Permission Denied on Scripts

```bash
chmod +x scripts/*.sh
```

## 📊 Performance

### Installation Speed Comparison

- **pip**: ~2-3 minutes
- **uv**: ~30-45 seconds (4-6x faster!)

### Inference Speed (approximate)

- **GPU (CUDA)**: ~50-100ms per image
- **CPU**: ~500-1000ms per image

## 🛠️ Development

### Install Development Dependencies

```bash
pip install -e ".[dev]"
```

### Code Quality Tools

```bash
# Format code
black app.py src/

# Lint
ruff check app.py src/

# Type check
mypy app.py src/
```

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

For issues and questions:

- Create an issue on GitHub
- Check logs in `logs/app.log`
- Review configuration in `config/config.yaml`

## 🎓 Credits

- **Swin Transformer V2**: Liu et al., Microsoft Research
- **timm**: Ross Wightman
- **Gradio**: Gradio Team

---

**Made with ❤️ by Mapin Team**
