# 转换为 ChatML 格式
import os
import shutil
import json
import random

input_dir = "Data_small"
output_dir = "Relatives_small"
# if os.path.exists(output_dir):
#     shutil.rmtree(output_dir)
os.makedirs(output_dir, exist_ok=True)

weights = []
for i in range(10):
    weights.append(2 ** (9-i))

# for mode in ['train', 'val']:
#     size = 50000 if mode == 'train' else 1000
#     for a in range(1, 4):
#         for b in range(a, 4):
#             fn = f'{mode}_{size}_{a}_{b}.json'
#             print(fn)
#             data_out_list = []
#             with open(os.path.join(input_dir, fn), "r", encoding='UTF-8') as f, open(os.path.join(output_dir, fn), "w", encoding='UTF-8') as fo:
#                 dataset = json.load(f)
#                 b = 1
#                 for data in dataset:
#                     if len(data['output']) > 10:
#                         data['output'] = data['output'][:10]
#                     out_content = random.choices(data['output'], weights[:1] + weights[11 - len(data['output']): ])[0]
#                     data_out = {
#                         "messages": [
#                             {
#                                 "role": "user",
#                                 "content": data["input"],
#                             },
#                             {
#                                 "role": "assistant",
#                                 "content": out_content,
#                             },
#                         ]
#                     }
#                     data_out_list.append(data_out)
#                 json.dump(data_out_list, fo, ensure_ascii=False, indent=4)

# test
size = 2000
for a in range(1, 4):
    for b in range(a, 4):
        fn = f'test_{size}_{a}_{b}.json'
        print(fn)
        data_out_list = []
        with open(os.path.join(input_dir, fn), "r", encoding='UTF-8') as f, open(os.path.join(output_dir, fn.split('.')[0] + '_prompt.json'), "w", encoding='UTF-8') as fo:
            dataset = json.load(f)
            b = 1
            for data in dataset:
                data_out = {
                    "messages": [
                        {
                            "role": "user",
                            "content": data["input"] + '让我们一步步思考得到答案：',
                        },
                        {
                            "role": "assistant",
                            "content": data["output"],
                        },
                    ]
                }
                data_out_list.append(data_out)
            json.dump(data_out_list, fo, ensure_ascii=False, indent=4)
