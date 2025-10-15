python evaluate.py \
    --model_path ./output/AdvertiseGenLoRA/1_1/checkpoint-100 \
    --test_data_path ./data/test_data/test_100_1_1.json \
    --result_dir ./result/ --output_size 20 \
    --max_length 100 \
    --cot True --cot_prompt 让我们一步步思考得出答案 --cot_num 0