import torch
import torchvision
from torchvision.models.detection import fasterrcnn_resnet50_fpn, FasterRCNN_ResNet50_FPN_Weights
from torchvision import models
import os

def download_and_save_models():
    """Download pretrained models and save them to models folder"""
    
    os.makedirs('models', exist_ok=True)
    
    print("Downloading Faster R-CNN model...")
    # Load Faster R-CNN
    weights = FasterRCNN_ResNet50_FPN_Weights.DEFAULT
    detection_model = fasterrcnn_resnet50_fpn(weights=weights)
    
    # Save detection model
    detection_path = 'models/fasterrcnn_resnet50_fpn.pth'
    torch.save(detection_model.state_dict(), detection_path)
    print(f"✓ Saved detection model to {detection_path}")
    
    print("\nDownloading ResNet50 classification model...")
    # Load ResNet50
    classification_model = models.resnet50(pretrained=True)
    
    # Save classification model
    classification_path = 'models/resnet50_imagenet.pth'
    torch.save(classification_model.state_dict(), classification_path)
    print(f"✓ Saved classification model to {classification_path}")
    
    print("\n✅ All models downloaded and saved successfully!")
    print(f"\nModel files:")
    print(f"  - {detection_path} ({os.path.getsize(detection_path) / (1024*1024):.1f} MB)")
    print(f"  - {classification_path} ({os.path.getsize(classification_path) / (1024*1024):.1f} MB)")

if __name__ == "__main__":
    download_and_save_models()
