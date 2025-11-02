
apt update
apt install python3-venv -y


python3 -m venv vllm-env
source vllm-env/bin/activate


pip install --upgrade pip
pip install "vllm[triton]"   

python -m vllm.entrypoints.openai.api_server \
  --model phamhai/Llama-3.2-3B-Instruct-Frog \
  --port 8000 \
  --max-model-len 20000 \
  --enable-auto-tool-choice \
  --tool-call-parser llama3_json \
  --api-key hai
