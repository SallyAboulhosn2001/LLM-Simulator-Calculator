# LLM Sampling Simulator

A Python-based educational simulator demonstrating how large language models select tokens using different sampling parameters.

## Features

- Weighted random sampling
- Temperature adjustment
- Top-K sampling
- Top-P sampling
- Input validation
- Token frequency analysis

## Technologies

- Python
- Python standard library
- Git

## Usage

Run the application:

```bash
python main.py
```

Modify the following parameters in `main.py` to experiment with different sampling configurations:

```python
temperature = 1.0
top_k = 5
top_p = 1.0
```

## Learning Objectives

- Understand LLM sampling mechanisms.
- Practice Python programming and debugging.
- Explore probability distributions.
- Apply input validation and version control.

## Limitations

This is an educational simulator that uses predefined token probabilities sorted in descending order. It does not interact with a real language model and does not implement repetition penalties or zero-temperature decoding.