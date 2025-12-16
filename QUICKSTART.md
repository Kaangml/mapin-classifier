# Mapin Classifier - Quick Start Guide

## 📦 What You Have

A professional-grade image classification system with:

- ✅ Production-ready Python application
- ✅ Modern project structure
- ✅ Docker support
- ✅ Comprehensive documentation
- ✅ Automated installation scripts
- ✅ Configuration management

## 🎯 Project Structure

```
mapin-classifier/
├── 📄 app.py                  # Main application
├── 📋 requirements.txt        # Dependencies
├── ⚙️  pyproject.toml         # Modern Python config (uv compatible)
├── 🐳 Dockerfile              # Container image
│
├── 📁 src/                    # Source code
│   ├── config_loader.py       # Config management
│   └── model.py               # ML model & inference
│
├── 📁 config/                 # Configuration
│   └── config.yaml            # Main settings
│
├── 📁 scripts/                # Utility scripts
│   ├── install.sh             # Auto-install dependencies
│   ├── run.sh                 # Launch application
│   └── test.sh                # Test installation
│
├── 📁 models/                 # Model checkpoints
│   └── ⚠️  best_model.pth     # YOU NEED TO ADD THIS!
│
└── 📁 logs/                   # Application logs
```

## 🚀 Installation (3 Steps)

### Step 1: Navigate to Project

```bash
cd mapin-classifier
```

### Step 2: Run Installation Script

```bash
chmod +x scripts/*.sh
./scripts/install.sh
```

This will:
- ✅ Create Python virtual environment
- ✅ Install all dependencies (with uv if available - 4x faster!)
- ✅ Set up configuration files
- ✅ Create necessary directories

### Step 3: Add Your Model

**IMPORTANT**: You need to place your trained model file:

```bash
# Copy your model to the models/ directory
cp /path/to/your/trained/best_model.pth models/best_model.pth

# Or create a symbolic link
ln -s /path/to/your/model/best_model.pth models/best_model.pth
```

## ✅ Verify Installation

```bash
./scripts/test.sh
```

This checks:
- Python installation
- Dependencies
- Configuration
- Model file

## 🎮 Running the Application

### Standard Launch

```bash
./scripts/run.sh
```

Then open: http://localhost:7860

### Manual Launch

```bash
source venv/bin/activate
python app.py
```

### With Custom Port

Edit `config/config.yaml`:

```yaml
gradio:
  server_port: 8080  # Change port
```

Or use environment variable:

```bash
export GRADIO_SERVER_PORT=8080
python app.py
```

## 🐳 Docker Deployment

### Option 1: Docker Compose (Easiest)

```bash
# Make sure model is in place
cp /path/to/best_model.pth models/

# Build and run
docker-compose up -d

# Check logs
docker-compose logs -f

# Stop
docker-compose down
```

### Option 2: Manual Docker

```bash
# Build image
docker build -t mapin-classifier .

# Run
docker run -d \
  -p 7860:7860 \
  -v $(pwd)/models:/app/models:ro \
  --name mapin-classifier \
  mapin-classifier

# Check logs
docker logs -f mapin-classifier

# Stop
docker stop mapin-classifier
```

## ⚙️ Configuration

### Quick Config Changes

Edit `config/config.yaml`:

```yaml
# Change class labels
classes:
  0: "Class_A"
  1: "Class_B"
  2: "Class_C"
  3: "Class_D"

# Change device (auto, cuda, cpu)
inference:
  device: "auto"

# Change server settings
gradio:
  server_name: "0.0.0.0"
  server_port: 7860
  share: false  # Set true for public URL
```

### Environment Variables

Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env`:

```env
MODEL_CHECKPOINT_PATH=./models/best_model.pth
DEVICE=cuda
GRADIO_SERVER_PORT=7860
LOG_LEVEL=INFO
```

## 📝 Usage Examples

### Web Interface

1. Open http://localhost:7860
2. Click "Upload Images"
3. Select one or multiple images
4. Click "Submit"
5. View predictions!

### Command Line Test

```bash
source venv/bin/activate
python -c "
from src.model import ModelInference

model = ModelInference(
    model_name='swinv2_tiny_window8_256',
    checkpoint_path='models/best_model.pth',
    class_mapping={0:'A', 1:'B', 2:'C', 3:'D'}
)

label, probs, _ = model.predict_single('path/to/test_image.jpg')
print(f'Prediction: {label}')
print(f'Probabilities: {probs}')
"
```

## 🔧 Troubleshooting

### "Model not found" Error

```bash
# Check if model exists
ls -lh models/best_model.pth

# If empty or missing, copy your model
cp /path/to/your/model.pth models/best_model.pth
```

### CUDA Out of Memory

Force CPU mode in `config/config.yaml`:

```yaml
inference:
  device: "cpu"
```

### Port Already in Use

Change port:

```yaml
gradio:
  server_port: 8080  # Or any other port
```

### Dependencies Not Installing

Try with uv (faster & more reliable):

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
source venv/bin/activate
uv pip install -r requirements.txt
```

## 📊 Performance Tips

### For Faster Package Installation

Use `uv` instead of `pip`:

```bash
# Install uv (one-time)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install packages (4-6x faster!)
uv pip install -r requirements.txt
```

### For Faster Inference

- Use GPU if available (auto-detected)
- Batch multiple images together
- Use smaller input size if accuracy permits

## 📚 Next Steps

1. ✅ Verify installation: `./scripts/test.sh`
2. ✅ Add your model: `cp your_model.pth models/best_model.pth`
3. ✅ Configure classes: Edit `config/config.yaml`
4. ✅ Run the app: `./scripts/run.sh`
5. 🎉 Start classifying!

## 🆘 Need Help?

- Check `logs/app.log` for detailed error messages
- Review `README.md` for full documentation
- Test installation: `./scripts/test.sh`

## 🎓 Key Features

✨ **Professional Grade**
- Proper error handling
- Comprehensive logging
- Configuration management
- Production-ready code

⚡ **Fast Setup**
- Automated installation
- uv support (4x faster than pip)
- Pre-configured settings

🐳 **Deployment Ready**
- Docker support
- Docker Compose config
- Easy scaling

📊 **ML Best Practices**
- Clean model abstraction
- Batch processing
- Proper preprocessing

---

**You're all set! 🚀**

Start with `./scripts/install.sh` and then `./scripts/run.sh`
