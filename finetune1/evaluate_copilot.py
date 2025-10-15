import os
import json
import torch
import tqdm
import argparse
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer

class TestDataset(Dataset):
    def __init__(self, test_set, tokenizer, cot_prompt, max_length):
        self.test_set = test_set
        self.tokenizer = tokenizer
        self.cot_prompt = cot_prompt
        self.max_length = max_length

    def __len__(self):
        return len(self.test_set)

    def __getitem__(self, idx):
        item = self.test_set[idx]
        prompt = item['input'] + self.cot_prompt + '：' if args.cot else item['input']
        inputs = self.tokenizer(prompt, return_tensors="pt", max_length=self.max_length, padding="max_length", truncation=True)
        return inputs, item['output']

def evaluate(model, tokenizer, test_set, args):
    correct_predictions = 0
    total = len(test_set)
    result = []

    dataset = TestDataset(test_set, tokenizer, args.cot_prompt, args.max_length)
    dataloader = DataLoader(dataset, batch_size=args.batch_size, shuffle=False)

    for batch in tqdm.tqdm(dataloader):
        inputs, correct_answer_lists = batch
        input_ids = inputs['input_ids'].squeeze(1)
        attention_mask = inputs['attention_mask'].squeeze(1)

        with torch.no_grad():
            outputs = model.generate(input_ids=input_ids, attention_mask=attention_mask, max_length=args.max_length, num_return_sequences=1, no_repeat_ngram_size=2)
        
        for i in range(len(outputs)):
            predicted = tokenizer.decode(outputs[i], skip_special_tokens=True)
            predicted = predicted.split(args.cot_prompt)[-1].strip() if args.cot else predicted.strip()

            correct = False
            correct_answer_list = correct_answer_lists[i]
            if any(answer in predicted[-10:] for answer in correct_answer_list):
                correct = True
                correct_predictions += 1

            if len(result) < args.output_size:
                result.append({'input': tokenizer.decode(input_ids[i], skip_special_tokens=True), 'predicted': predicted, 'correct_answer': correct_answer_list, 'correct': correct})

    accuracy = round(correct_predictions / total * 100, 2)
    print(f"accuracy = {accuracy:.2f}%")

    # Create the result directory if it does not exist
    os.makedirs(args.result_dir, exist_ok=True)

    # Create the file path
    file_path = os.path.join(args.result_dir, f"result_{args.model_path.split('/')[-1]}_{accuracy}.json")

    # Write the results to the file
    with open(file_path, 'w', encoding='UTF-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=4)

    print(f"Results saved to {file_path}")
    return accuracy, result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_path', type=str, default='./MiniCPM3-4B')
    parser.add_argument('--test_data_path', type=str, default='./data/Relatives/dev.json')
    parser.add_argument('--result_dir', type=str, default='./result')
    parser.add_argument('--output_size', type=int, default=50)
    parser.add_argument('--cot', type=bool, default=True)
    parser.add_argument('--cot_prompt', type=str, default='让我们一步步思考得出答案')
    parser.add_argument('--max_length', type=int, default=100)
    parser.add_argument('--temperature', type=float, default=1)
    parser.add_argument('--top_k', type=int, default=10)
    parser.add_argument('--top_p', type=float, default=0.8)
    parser.add_argument('--batch_size', type=int, default=8)  # Add batch size argument
    args = parser.parse_args()

    # Load model and tokenizer
    model = AutoModelForCausalLM.from_pretrained(args.model_path, trust_remote_code=True)
    tokenizer = AutoTokenizer.from_pretrained(args.model_path, trust_remote_code=True)

    # Load test set
    with open(args.test_data_path, 'r', encoding='UTF-8') as f:
        test_set = json.load(f)
    test_set = test_set[:300]

    # Evaluate the model
    evaluate(model, tokenizer, test_set, args)