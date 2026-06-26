# Swin Image Classifier

Swin Transformer V2 tabanlı görüntü sınıflandırma sistemi. Gradio web arayüzü, YAML konfigürasyonu ve Docker desteği ile production-ready deployment.

## Özellikler

- **Model**: Swin Transformer V2 (`swinv2_tiny_window8_256`) via timm
- **Web Arayüzü**: Gradio UI — tek veya toplu görüntü sınıflandırma
- **Docker**: `docker-compose up` ile tek komut kurulum
- **Hızlı Kurulum**: `uv` desteği (pip'e kıyasla 4-6x daha hızlı)
- **Esnek Konfigürasyon**: YAML + ortam değişkeni override

## Gereksinimler

- Python 3.9+
- CUDA GPU (opsiyonel — CPU da çalışır)
- ~2GB disk alanı, ~1GB RAM (GPU için 4GB önerilir)

## Hızlı Başlangıç

### 1. Kurulum

```bash
git clone https://github.com/Kaangml/swin-image-classifier.git
cd swin-image-classifier
chmod +x scripts/*.sh
./scripts/install.sh
```

Script otomatik olarak `uv` varsa onu kullanır, yoksa pip ile devam eder.

### 2. Model Dosyası

Eğitilmiş model checkpoint'ini yerleştir:

```bash
cp /path/to/best_model.pth models/best_model.pth
```

Veya `config/config.yaml` içinde yolu güncelle:

```yaml
model:
  checkpoint_path: "./models/best_model.pth"
```

### 3. Çalıştır

```bash
./scripts/run.sh
# veya
source venv/bin/activate && python app.py
```

Arayüz: `http://localhost:7860`

## Docker ile Deployment

```bash
# Model dosyasını koy
cp /path/to/best_model.pth models/

# Başlat
docker compose up -d

# Loglar
docker compose logs -f

# Durdur
docker compose down
```

Manuel build:

```bash
docker build -t swin-image-classifier .

docker run -d \
  -p 7860:7860 \
  -v $(pwd)/models:/app/models:ro \
  -v $(pwd)/logs:/app/logs \
  --name swin-image-classifier \
  swin-image-classifier
```

## Proje Yapısı

```
swin-image-classifier/
├── app.py                  # Ana uygulama
├── requirements.txt        # Bağımlılıklar
├── pyproject.toml          # Modern Python config (uv uyumlu)
├── Dockerfile
├── docker-compose.yml
├── .env.example            # Ortam değişkenleri şablonu
│
├── src/
│   ├── config_loader.py    # Konfigürasyon yönetimi
│   └── model.py            # Model yükleme ve inference
│
├── config/
│   └── config.yaml         # Ana konfigürasyon
│
├── scripts/
│   ├── install.sh
│   └── run.sh
│
├── models/                 # Model checkpoint'leri (sen koyarsın)
└── logs/
```

## Konfigürasyon

`config/config.yaml`:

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
  share: false

inference:
  device: "auto"  # auto, cuda, cpu
```

`.env` ile override:

```bash
MODEL_CHECKPOINT_PATH=./models/best_model.pth
DEVICE=cuda
GRADIO_SERVER_PORT=7860
LOG_LEVEL=INFO
```

## Kullanım

### Python API

```python
from src.config_loader import get_config
from src.model import ModelInference

config = get_config()

model = ModelInference(
    model_name="swinv2_tiny_window8_256",
    checkpoint_path="./models/best_model.pth",
    class_mapping={0: "A", 1: "B", 2: "C", 3: "D"}
)

# Tek görüntü
label, probs, _ = model.predict_single("image.jpg")

# Toplu tahmin
label, avg_probs, details = model.predict_batch(["img1.jpg", "img2.jpg"])
```

## Performans

| Kurulum | Süre |
|---|---|
| pip | ~2-3 dk |
| uv | ~30-45 sn |

| Cihaz | Inference |
|---|---|
| GPU (CUDA) | ~50-100ms/görüntü |
| CPU | ~500-1000ms/görüntü |

## Lisans

MIT — detaylar için `LICENSE` dosyasına bak.

## Kaynaklar

- [Swin Transformer V2](https://arxiv.org/abs/2111.09883) — Liu et al., Microsoft Research
- [timm](https://github.com/huggingface/pytorch-image-models) — Ross Wightman
- [Gradio](https://gradio.app)
