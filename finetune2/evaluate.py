import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import argparse
import json
import tqdm
import os
import random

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
#         outputs = model.generate(input_ids=inputs['input_ids'], max_new_tokens=100, num_return_sequences=1, no_repeat_ngram_size=2)
#         print(outputs)
#     answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
#     print(answer)
#     answer = answer.split(cot_prompt)[-1].strip()
#     print(answer)
#     return answer

cot_prompt = [
    '让我们一步步思考这个问题：',
    '只回答答案：',
    '',
]

def evaluate(model, tokenizer, test_set, args, result_name):
    correct_predictions = 0
    similarity = 0
    total = len(test_set)
    result = []
    printed = 2
    
    for i, item in enumerate(tqdm.tqdm(test_set)):
        prompt = item['input'] + cot_prompt[args.cot_prompt_type] if args.cot else item['input']
        correct_answer_list = item['output']
        # inputs = tokenizer(prompt, return_tensors="pt").to(device)
        # with torch.no_grad():
        #     outputs = model.generate(input_ids=inputs['input_ids'], attention_mask=inputs['attention_mask'], max_new_tokens=args.max_new_tokens, num_return_sequences=1, no_repeat_ngram_size=2, pad_token_id=tokenizer.eos_token_id)
        # predicted = tokenizer.decode(outputs[0], skip_special_tokens=True)[-10:]
        # predicted = predicted.split(prompt)[-1].strip()
        predicted = model.chat(tokenizer, query=prompt, pad_token_id=tokenizer.pad_token_id)[0]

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
            if printed:
                print(result[-1])
                printed -= 1
    
    accuracy = correct_predictions / total * 100
    similarity = similarity / total * 100
    print(f"accuracy = {accuracy:.1f}%")
    print(f"similarity = {similarity:.2f}%")
    file_path = os.path.join(args.result_dir, f"{result_name}_{accuracy:.1f}_{similarity:.2f}.json")

    with open(file_path, "w", encoding='UTF-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=4)
    print(f"Results saved to {file_path}")

def evaluate_prompt(model, tokenizer, test_set, prompt_set, args, result_name):
    correct_predictions = 0
    similarity = 0
    total = len(test_set)
    result = []
    printed = 2

    for i, item in enumerate(tqdm.tqdm(test_set)):
        prompt = ''
        for _ in range(args.cot_num):
            qa = random.choice(prompt_set)
            prompt += '问：' + qa['input'] + '\n' + '答：' + qa['solution'] + '\n'
        prompt += '问：' + item['input'] + '\n' + '答：'
        correct_answer_list = item['output']
        # inputs = tokenizer(prompt, return_tensors="pt").to(device)
        # with torch.no_grad():
        #     outputs = model.generate(input_ids=inputs['input_ids'], attention_mask=inputs['attention_mask'], max_new_tokens=args.max_new_tokens, num_return_sequences=1, no_repeat_ngram_size=2, pad_token_id=tokenizer.eos_token_id)
        # predicted = tokenizer.decode(outputs[0], skip_special_tokens=True)[-10:]
        # predicted = predicted.split(prompt)[-1].strip()
        predicted = model.chat(tokenizer, query=prompt, pad_token_id=tokenizer.pad_token_id)[0]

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
            if printed:
                print(result[-1])
                printed -= 1
    
    accuracy = correct_predictions / total * 100
    similarity = similarity / total * 100
    print(f"accuracy = {accuracy:.1f}%")
    print(f"similarity = {similarity:.2f}%")
    file_path = os.path.join(args.result_dir, f"{result_name}_{accuracy:.1f}_{similarity:.2f}.json")

    with open(file_path, "w", encoding='UTF-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=4)
    print(f"Results saved to {file_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_path', type=str, default='./MiniCPM3-4B')
    parser.add_argument('--test_data_path', type=str, default='./data/test_data/test_100_')
    parser.add_argument('--prompt_data_path', type=str, default='./data/test_data/test_5000_')
    parser.add_argument('--result_dir', type=str, default='./result/')
    parser.add_argument('--output_size', type=int, default=100)
    parser.add_argument('--cot', type=bool, default=True)
    parser.add_argument('--cot_prompt_type', type=int, default=0) # 2: manual
    parser.add_argument('--cot_num', type=int, default=0)
    parser.add_argument('--max_new_tokens', type=int, default=240)
    parser.add_argument('--temperature', type=float, default=1)
    parser.add_argument('--top_k', type=int, default=100)
    parser.add_argument('--top_p', type=float, default=1)
    args = parser.parse_args()

    if args.cot_prompt_type != 3:
        # model_path = "./MiniCPM-2B-sft-bf16"
        # tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
        # model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
        # model.to(device)
        # print(f"Successfully load model from {model_path}")
        # for x in range(1, 5):
        #     test_data_path = args.test_data_path + f"{x}_{x}.json"
        #     with open(test_data_path, "r", encoding='UTF-8') as file:
        #         test_set = json.load(file)
        #     print(test_set[0])
        #     print(f"Start evaluating model {model_path} on {test_data_path}")
        #     result_name = model_path.split('/')[-1] + f'_{x}_type{args.cot_prompt_type}'
        #     evaluate(model, tokenizer, test_set, args, result_name)

        model_path = "./MiniCPM3-4B"
        tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
        model.to(device)
        print(f"Successfully load model from {model_path}")
        for x in range(1, 5):
            test_data_path = args.test_data_path + f"{x}_{x}.json"
            with open(test_data_path, "r", encoding='UTF-8') as file:
                test_set = json.load(file)
            print(test_set[0])
            print(f"Start evaluating model {model_path} on {test_data_path}")
            result_name = model_path.split('/')[-1] + f'_{x}_type{args.cot_prompt_type}'
            evaluate(model, tokenizer, test_set, args, result_name)

    else:
        model_path = "./MiniCPM-2B-sft-bf16"
        tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
        model.to(device)
        print(f"Successfully load model from {model_path}")
        for x in range(1, 5):
            break
            for prompt_num in [0, 2]:
                args.cot_num = prompt_num
                test_data_path = args.test_data_path + f"{x}_{x}.json"
                prompt_data_path = args.prompt_data_path + f"{x}_{x}.json"
                with open(test_data_path, "r", encoding='UTF-8') as file:
                    test_set = json.load(file)
                with open(prompt_data_path, "r", encoding='UTF-8') as file:
                    prompt_set = json.load(file)
                print(test_set[0])
                print(f"Start evaluating model {model_path} on {test_data_path}")
                result_name = model_path.split('/')[-1] + f'_{x}_{prompt_num}prompt'
                evaluate_prompt(model, tokenizer, test_set, prompt_set, args, result_name)
        model_path = "./MiniCPM3-4B"
        tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
        model.to(device)
        print(f"Successfully load model from {model_path}")
        for x in range(2, 3):
            for prompt_num in [2]:
                if x == 1 and prompt_num == 0:
                    continue
                args.cot_num = prompt_num
                test_data_path = args.test_data_path + f"{x}_{x}.json"
                prompt_data_path = args.prompt_data_path + f"{x}_{x}.json"
                with open(test_data_path, "r", encoding='UTF-8') as file:
                    test_set = json.load(file)
                with open(prompt_data_path, "r", encoding='UTF-8') as file:
                    prompt_set = json.load(file)
                print(test_set[0])
                print(f"Start evaluating model {model_path} on {test_data_path}")
                result_name = model_path.split('/')[-1] + f'_{prompt_num}prompt_{x}'
                evaluate_prompt(model, tokenizer, test_set, prompt_set, args, result_name)