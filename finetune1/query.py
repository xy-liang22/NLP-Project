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

res, history = model.chat(tokenizer, query="李春悦是白永宁的妈妈，李春悦叫李燕庆姊妹，李康义是李燕庆的老公。则白永宁应该叫李康义？只回答答案：", max_length=200, top_p=1)
print(res)
print(history)
# res2, history2 = model.chat(tokenizer, query="你确定吗？", max_length=200)
# print(res2)
# print(history2)