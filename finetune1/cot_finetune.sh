formatted_time=$(date +"%Y%m%d%H%M%S")
echo $formatted_time


# deepspeed --include localhost:1 finetune_cot.py \
#     --model_name_or_path ./MiniCPM-2B-sft-bf16 \
#     --output_dir output/CotFinetune/$formatted_time/ \
#     --train_data_path data/AdvertiseGenChatML/train.json \
#     --eval_data_path data/AdvertiseGenChatML/dev.json \
#     --learning_rate 5e-5 --per_device_train_batch_size 32 \
#     --per_device_eval_batch_size 64  --model_max_length 384 --bf16 --use_lora \
#     --gradient_accumulation_steps 1 --warmup_steps 100 \
#     --max_steps 3000 --weight_decay 0.01 \
#     --evaluation_strategy steps --eval_steps 500 \
#     --save_strategy steps --save_steps 500 --seed 42 \
#     --log_level info --logging_strategy steps --logging_steps 10 \
#     --deepspeed configs/ds_config_zero3_offload.json

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_1_1/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_1_1.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_1_1.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_1_2/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_1_2.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_1_2.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 10 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_1_3/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_1_3.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_1_3.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_1_4/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_1_4.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_1_4.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_2_2/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_2_2.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_2_2.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_2_3/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_2_3.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_2_3.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_2_4/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_2_4.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_2_4.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_3_3/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_3_3.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_3_3.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20

python finetune_cot.py \
    --model_name_or_path ./MiniCPM3-4B \
    --output_dir output/CotFinetune/cot_3_4/ \
    --train_data_path data/Relatives_cot_correctness_large/train_50000_3_4.json \
    --eval_data_path data/Relatives_cot_correctness_large/val_1000_3_4.json \
    --learning_rate 5e-5 --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8  --model_max_length 384 --bf16 --use_lora \
    --gradient_accumulation_steps 1 --warmup_steps 50 \
    --max_steps 100 --weight_decay 0.01 \
    --evaluation_strategy steps --eval_steps 500 \
    --save_strategy steps --save_steps 100 --seed 42 \
    --log_level info --logging_strategy steps --logging_steps 20