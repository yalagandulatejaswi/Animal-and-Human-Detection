# Video Detection & Classification System

Detects and classifies humans and animals in videos with optional OCR.

## Project Structure

```
task1/
├── app.py                  # Main Streamlit application
├── model.py                # Script to download pretrained models
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── src/                   # Source code modules
│   ├── detection.py       # Object detection (Faster R-CNN)
│   ├── classification.py  # Classification (ResNet50)
│   ├── ocr.py            # OCR functionality (EasyOCR)
│   └── utils.py          # Utility functions
├── models/               # Pretrained model files
│   ├── fasterrcnn_resnet50_fpn.pth
│   └── resnet50_imagenet.pth
├── data/                 # Training/validation data
│   ├── train/
│   └── val/
├── uploads/              # Uploaded files
└── outputs/              # Processed results
```

## Setup

1. Clone the repository:
```bash
git clone <your-repo-url>
cd task1
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. **Download model files (Required - ~260 MB total):**
```bash
python model.py
```

This will automatically download and save the pretrained models to the `models/` folder:
- `models/fasterrcnn_resnet50_fpn.pth` - Detection model (~160 MB)
- `models/resnet50_imagenet.pth` - Classification model (~98 MB)

**Note:** Model files are not included in the repository due to their large size. You must run `model.py` before using the application.

## Run

```bash
streamlit run app.py
```

## Pipeline

1. **Frame Extraction** - Extract frames from video
2. **Detection** - Faster R-CNN detects objects
3. **Crop Objects** - Extract detected regions
4. **Classification** - ResNet18 classifies human/animal
5. **Draw Boxes** - Visualize results
6. **OCR** (optional) - Extract text from frames
7. **Save Output** - Generate processed video

## Training

Place your dataset in:
- `data/train/human/` - Human images
- `data/train/animal/` - Animal images
- `data/val/human/` - Validation humans
- `data/val/animal/` - Validation animals

For detection training, create `data.yaml`:
```yaml
train: data/train
val: data/val
nc: 2
names: ['human', 'animal']
```

## Models

Model files are stored in the `models/` folder:
- **Detection**: Faster R-CNN with ResNet50-FPN (pretrained on COCO dataset)
  - File: `models/fasterrcnn_resnet50_fpn.pth`
  - Detects objects and draws bounding boxes
- **Classification**: ResNet50 (pretrained on ImageNet dataset)
  - File: `models/resnet50_imagenet.pth`
  - Classifies detected objects as "Human" or "Animal"
- **OCR**: EasyOCR (downloaded automatically when enabled)

**Important:** Model files are NOT included in Git due to their size (~260 MB). Run `python model.py` to download them.

## Git Repository

The following files/folders are excluded from Git (see `.gitignore`):
- `models/` - Model files (too large, download via `model.py`)
- `outputs/` - Generated results
- `uploads/` - Temporary uploads
- `data/` - Training datasets
- `__pycache__/` - Python cache files

Only source code, configuration files, and documentation are tracked in Git.
## Results
![alt text](<outputs/detected (6).jpg>)
![alt text](image.png)