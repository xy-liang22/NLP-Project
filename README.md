# NLP Course Project: Relation Reasoning with LLMs

## Overview

This project explores relation reasoning in natural language processing by generating a custom dataset focused on family relationships. The dataset includes various names, relationship descriptions, and questions about addressing relatives.

## Methodology

- **Dataset Generation:** Created synthetic data with diverse names and relationship scenarios.
- **Model Fine-Tuning:** Fine-tuned MiniCPM-2B and MiniCPM-4B models on the dataset.
- **Chain-of-Thought (CoT):** Incorporated CoT prompting to guide models through reasoning steps.

## Findings

- Chain-of-Thought significantly improves the models' ability to understand and answer complex relationship queries.
- Fine-tuned models with CoT achieve higher accuracy in naming relatives compared to direct answering.

## Usage

1. Clone the repository.
2. Prepare the dataset as described in `data/`.
3. Run fine-tuning scripts for MiniCPM-2B and MiniCPM-4B.
4. Evaluate model performance using provided test cases.

## Acknowledgements

- MiniCPM models
- NLP course instructors

## License

This project is for educational purposes.