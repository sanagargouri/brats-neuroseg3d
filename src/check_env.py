import torch
import monai
import nibabel

print("PyTorch      :", torch.__version__)
print("MONAI        :", monai.__version__)
print("nibabel      :", nibabel.__version__)
print("CUDA dispo   :", torch.cuda.is_available())

if torch.cuda.is_available():
    props = torch.cuda.get_device_properties(0)
    print("GPU          :", props.name)
    print("VRAM totale  : %.1f Go" % (props.total_memory / 1024**3))

    # Mini test : convolution 3D en précision mixte sur le GPU
    x = torch.randn(1, 4, 96, 96, 96, device="cuda")
    conv = torch.nn.Conv3d(4, 16, kernel_size=3, padding=1).cuda()
    with torch.autocast(device_type="cuda", dtype=torch.float16):
        y = conv(x)
    print("Test Conv3D  : OK, sortie", tuple(y.shape))
    print("VRAM utilisée: %.2f Go" % (torch.cuda.max_memory_allocated() / 1024**3))
else:
    print("Attention : PyTorch ne voit pas le GPU (version CPU installée ?)")