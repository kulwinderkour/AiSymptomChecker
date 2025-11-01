import kagglehub
import os
import shutil

print("📦 Downloading dataset from Kaggle...")
path = kagglehub.dataset_download("niyarrbarman/symptom2disease")

# find the CSV
dataset_file = os.path.join(path, "symptom2disease.csv")

# move it to chatbot folder
target_path = os.path.join(os.path.dirname(__file__), "symptom2disease.csv")

if os.path.exists(dataset_file):
    shutil.copy(dataset_file, target_path)
    print(f"✅ Dataset copied to chatbot folder: {target_path}")
else:
    print("⚠️ Could not find 'symptom2disease.csv' inside the Kaggle dataset folder.")
