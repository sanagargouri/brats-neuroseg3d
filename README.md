# NeuroSeg 3D

Segmentation 3D de tumeurs cérébrales (gliomes) à partir d'IRM multimodales (T1, T1ce, T2, FLAIR), avec le jeu de données BraTS du Medical Segmentation Decathlon.

## Objectifs
- Segmenter trois régions : tumeur entière (WT), cœur tumoral (TC) et tumeur rehaussée (ET)
- Comparer nnU-Net et MONAI à ressources égales (RTX 3050, 6 Go)
- Évaluer avec le score Dice et la distance HD95
- Proposer une application web de visualisation (FastAPI, NiiVue, Docker)

## Statut
Projet en pause, au début de son développement. La comparaison des modèles et l'application web ne sont pas encore réalisées.

> Projet d'apprentissage, pas un dispositif médical.

## Réinstallation du projet

Prérequis : Git, Python 3.11, pilote NVIDIA, environ 15 Go libres.

```powershell
# Cloner et installer
New-Item -ItemType Directory -Force C:\Projets
cd C:\Projets
git clone https://github.com/sanagargouri/brats-neuroseg3d.git
cd brats-neuroseg3d
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cu126

# Vérifier que le GPU est détecté (doit afficher True)
.venv\Scripts\python.exe -c "import torch; print(torch.cuda.is_available())"

# Dataset
New-Item -ItemType Directory -Force data\raw
curl.exe -L -C - -o data\raw\Task01_BrainTumour.tar https://msd-for-monai.s3-us-west-2.amazonaws.com/Task01_BrainTumour.tar
tar -xf data\raw\Task01_BrainTumour.tar -C data\raw --exclude=imagesTs

# Vérification du dataset
Get-ChildItem data\raw\Task01_BrainTumour
(Get-ChildItem data\raw\Task01_BrainTumour\imagesTr -Filter BRATS*).Count

# Supprimer l'archive (seulement si la vérification est correcte)
Remove-Item data\raw\Task01_BrainTumour.tar

# Ouvrir le notebook
.venv\Scripts\python.exe -m jupyter lab notebooks\01_brats_segmentation_3d.ipynb
```

Source des données : Medical Segmentation Decathlon (http://medicaldecathlon.com/), licence CC-BY-SA 4.0.
