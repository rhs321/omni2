import os
import socket
import requests
from huggingface_hub import snapshot_download


os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
os.environ["http_proxy"] = "http://localhost:7904"
os.environ["https_proxy"] = "http://localhost:7904"
print(requests.get("https://hf-mirror.com").status_code)

# 模型名称
repo_id = "black-forest-labs/FLUX.1-dev"
# 本地存储地址
local_dir = "/liymai24/hf_cache/hub/black-forest-labs/FLUX.1-dev"

snapshot_download(
    repo_id=repo_id,
    local_dir=local_dir,
    token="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",
    local_dir_use_symlinks=False,
    resume_download=True
)

repo_id = "Qwen/Qwen2.5-VL-3B-Instruct"
# 本地存储地址
local_dir = "/liymai24/hf_cache/hub/Qwen/Qwen2.5-VL-3B-Instruct"

snapshot_download(
    repo_id=repo_id,
    local_dir=local_dir,
    token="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",
    local_dir_use_symlinks=False,
    resume_download=True
)