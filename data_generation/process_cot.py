# 转换为 ChatML 格式
import os
import shutil
import json
import random

input_dir = "Data_cot_small"
output_dir = "Relatives_cot_small"
if os.path.exists(output_dir):
    shutil.rmtree(output_dir)
os.makedirs(output_dir, exist_ok=True)

weights = []
for i in range(10):
    weights.append(2 ** (9-i))

size = {'train':10000, 'val':1000, 'test':5000}

for mode in ['train', 'val', 'test']:
    for a in range(1, 4):
        for b in range(a, 5):
            fn = f'{mode}_{size[mode]}_{a}_{b}.json'
            print(fn)
            data_out_list = []
            with open(os.path.join(input_dir, fn), "r", encoding='UTF-8') as f, open(os.path.join(output_dir, fn), "w", encoding='UTF-8') as fo:
                dataset = json.load(f)
                for data in dataset:
                    data_out = {
                        "messages": [
                            {
                                "role": "user",
                                "content": data["input"],
                            },
                            {
                                "role": "assistant",
                                "content": data["solution"],
                                "answer": data["output"],
                            },
                        ]
                    }
                    data_out_list.append(data_out)
                json.dump(data_out_list, fo, ensure_ascii=False, indent=4)

# # test
# size = 10000
# for a in range(1, 5):
#     for b in range(a, 5):
#         fn = f'test_{size}_{a}_{b}.json'
#         print(fn)
#         data_out_list = []
#         with open(os.path.join(input_dir, fn), "r", encoding='UTF-8') as f, open(os.path.join(output_dir, fn), "w", encoding='UTF-8') as fo:
#             dataset = json.load(f)
#             for data in dataset:
#                 data_out = {
#                     "messages": [
#                         {
#                             "role": "user",
#                             "content": data["input"],
#                         },
#                         {
#                             "role": "assistant",
#                             "content": data["output"],
#                         },
#                     ]
#                 }
#                 data_out_list.append(data_out)
#             json.dump(data_out_list, fo, ensure_ascii=False, indent=4)
