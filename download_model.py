from huggingface_hub import hf_hub_download
import shutil, os

os.makedirs("models", exist_ok=True)

repo_id = "akhaliq/AnimeGANv2-ONNX"
filename = "face_paint_512_v2_0.onnx"

try:
    print(f"Downloading {filename} from {repo_id}")
    path = hf_hub_download(repo_id=repo_id, filename=filename)
    dest = os.path.join("models", "animeganv2.onnx")
    shutil.copy(path, dest)
    print("✅ Saved model to", dest)
except Exception as e:
    print("❌ Download failed:", e)
