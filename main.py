import random

candidates = ["Dog", "Cat", "Rabbit", "Bird", "Fish"]
probabilities = [0.50, 0.25, 0.15, 0.07, 0.03]

temperature = 1.0
top_k= 5
top_p=1.0

if temperature<=0:
    raise ValueError("Temperature must be greater than 0.")

if top_k < 0 or top_k > len(candidates):
    raise ValueError("Invalid Top_k value.")

if top_p<=0 or top_p>1:
    raise ValueError("Top_P must be between 0 and 1.")
adjusted_weights = []

for probability in probabilities:
    weight = probability ** (1 / temperature)
    adjusted_weights.append(weight)

filtered_candidates=candidates[:top_k]
filtered_weights=adjusted_weights[:top_k]

total_weight = sum(filtered_weights)
cumulative_probability=0
top_p_candidates=[]
top_p_weights=[]

for i in range(len(filtered_candidates)):
    top_p_candidates.append(filtered_candidates[i])
    top_p_weights.append(filtered_weights[i])

    cumulative_probability+=filtered_weights[i]/total_weight

    if cumulative_probability>=top_p:
        break
selected = random.choices(
    top_p_candidates,
    weights=top_p_weights,
    k=10000
)

for candidate in candidates:
    print(candidate, selected.count(candidate))