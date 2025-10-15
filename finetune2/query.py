import torch
from tqdm import tqdm
from transformers import AutoModelForCausalLM, AutoTokenizer

# path = "./MiniCPM-2B-sft-bf16"
path = "./MiniCPM3-4B"
print(path)
tokenizer = AutoTokenizer.from_pretrained(path)
model = AutoModelForCausalLM.from_pretrained(
    path, torch_dtype=torch.bfloat16, device_map="cuda", trust_remote_code=True
)

res, history = model.chat(tokenizer, query="全晶叫曹婉如母亲，曹文豪是曹婉如的父亲，曹艺琼是曹文豪的姊妹。那么曹艺琼是全晶的什么？不要过程，直接得出答案：", max_length=200, top_p=1)
print(res)
print(history)
# res2, history2 = model.chat(tokenizer, query="你确定吗？", max_length=200)
# print(res2)
# print(history2)