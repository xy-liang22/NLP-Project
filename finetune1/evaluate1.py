import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from sklearn.metrics import accuracy_score
import argparse
import json
import tqdm
import os

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# model.to(device)

# test_set = [
#     # {"question": "99 - 5", "answer": "94"},
#     # {"question": "15 + 25", "answer": "40"},
#     {"question": "石翠兰是蓝福英的妻子，石迎是石翠兰的姊妹。那么石迎是蓝福英的？", "answer": ['姨子', '妻姨']}
# ]

# cot_prompt = "让我们一步步思考得出答案:"

# def generate_cot_answer(question):

#     prompt = f"{question} {cot_prompt}"
#     inputs = tokenizer(prompt, return_tensors="pt")
#     with torch.no_grad():
#         outputs = model.generate(input_ids=inputs['input_ids'], max_length=100, num_return_sequences=1, no_repeat_ngram_size=2)
#         print(outputs)
#     answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
#     print(answer)
#     answer = answer.split(cot_prompt)[-1].strip()
#     print(answer)
#     return answer

def evaluate(model, tokenizer, test_set, args, result_name):
    correct_predictions = 0
    similarity = 0
    total = len(test_set)
    result = []
    # printed = 5
    
    for i, item in enumerate(tqdm.tqdm(test_set)):
        prompt = item['input'] + args.cot_prompt + '：' if args.cot else item['input']
        correct_answer_list = item['output']
        # inputs = tokenizer(prompt, return_tensors="pt").to(device)
        # with torch.no_grad():
        #     outputs = model.generate(input_ids=inputs['input_ids'], attention_mask=inputs['attention_mask'], max_length=args.max_length, num_return_sequences=1, no_repeat_ngram_size=2, pad_token_id=tokenizer.eos_token_id)
        # predicted = tokenizer.decode(outputs[0], skip_special_tokens=True)[-10:]
        # predicted = predicted.split(prompt)[-1].strip()
        predicted = model.chat(tokenizer, query=prompt, max_length=args.max_length, pad_token_id=tokenizer.pad_token_id)[0]

        correct = False
        sim = 0
        predicted_set = set(predicted[-10:])
        for answer in correct_answer_list[:10]:
            if answer in predicted[-10:]:
                correct = True
                sim = 1
                break
            sim = max(sum(1 for char in answer if char in predicted_set) / len(answer), sim)
        
        correct_predictions += 1 if correct else 0
        similarity += sim
        
        if i < args.output_size:
            result.append({'input':prompt, 'predicted': predicted, 'correct_answer': correct_answer_list, 'correct': correct})
            # if printed:
            #     print(result[-1])
            #     printed -= 1
        
        # predicted_answer = generate_cot_answer(question)
        
        # print(f"Question: {question}")
        # print(f"Predicted Answer: {predicted_answer}")
        # print(f"Correct Answer: {correct_answer}")
        # print("-" * 40)

        # for answer in correct_answer:
        #     if answer in predicted_answer:
        #         correct_predictions += 1
        #         break
    
    accuracy = correct_predictions / total * 100
    similarity = similarity / total * 100
    print(f"accuracy = {accuracy}%")
    print(f"similarity = {similarity:.2f}%")
    file_path = os.path.join(args.result_dir, f"{result_name}_{accuracy}_{similarity:.2f}.json")

    with open(file_path, "w", encoding='UTF-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=4)
    print(f"Results saved to {file_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_path', type=str, default='./MiniCPM3-4B')
    parser.add_argument('--test_data_path', type=str, default='./data/Relatives/dev.json')
    parser.add_argument('--result_dir', type=str, default='./result/')
    parser.add_argument('--output_size', type=int, default=100)
    parser.add_argument('--cot', type=bool, default=True)
    parser.add_argument('--cot_prompt', type=str, default='让我们一步步思考得出答案')
    parser.add_argument('--cot_num', type=int, default=0)
    parser.add_argument('--max_length', type=int, default=240)
    parser.add_argument('--temperature', type=float, default=1)
    parser.add_argument('--top_k', type=int, default=100)
    parser.add_argument('--top_p', type=float, default=1)
    args = parser.parse_args()

    # model_dir = "./output/AdvertiseGenLoRA"
    # for a in range(1, 3):
    #     for b in range(a, 3):
    #         for size in [100, 200]:
    #             model_path = os.path.join(model_dir, f'{a}_{b}/checkpoint-100')
    #             tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
    #             model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
    #             print(f"Successfully load model from {model_path}")

    #             for x in range(1, 3):
    #                 test_data_path = f"./data/Relatives_cot_correctness_small/test_100_{x}_{x}.json"
    #                 with open(test_data_path, "r", encoding='UTF-8') as file:
    #                     test_set = json.load(file)
    #                 print(test_set[0])
    #                 print(f"Start evaluating model {model_path} on {test_data_path}")
    #                 result_name = model_dir.split('/')[-1] + f'_{a}_{b}_{size}_{x}'
    #                 evaluate(model, tokenizer, test_set, args, result_name)

    model_dir = "./output/GenCot_old"
    for a in range(1, 4):
        for b in range(a, 5):
            for step in [1500]:
                model_path = os.path.join(model_dir, f'{a}_{b}/checkpoint-{step}')
                tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
                model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
                model.to(device)
                print(f"Successfully load model from {model_path}")

                for x in range(1, 5):
                    if a == 1 and b == 1 and x <= 2:
                        continue
                    test_data_path = f"./data/test_data/test_100_{x}_{x}.json"
                    with open(test_data_path, "r", encoding='UTF-8') as file:
                        test_set = json.load(file)
                    print(test_set[0])
                    print(f"Start evaluating model {model_path} on {test_data_path}")
                    result_name = model_dir.split('/')[-1] + f'_{a}_{b}_{x}_{step}'
                    evaluate(model, tokenizer, test_set, args, result_name)
