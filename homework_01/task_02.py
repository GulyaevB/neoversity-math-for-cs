
import numpy as np

# User profile: Action, Comedy, Drama
user = np.array([8, 2, 5])

# Movie vectors
movies = {
    "Action Movie": np.array([9, 1, 2]),
    "Comedy Movie": np.array([1, 9, 8]),
    "Drama Movie": np.array([7, 2, 6])
}


# Cosine similarity function
def cosine_similarity(u, v):
    dot_product = np.dot(u, v)
    norm_u = np.linalg.norm(u)
    norm_v = np.linalg.norm(v)

    return dot_product / (norm_u * norm_v)


# Calculate user vector norm
user_norm = np.linalg.norm(user)

print("User profile:", user)
print(f"User vector norm: {user_norm:.6f}")

# Calculate similarity scores
scores = {}

print("\nCosine similarity scores:")

for name, vector in movies.items():
    score = cosine_similarity(user, vector)
    scores[name] = score
    print(f"{name}: {score:.6f}")

# Find the best matching movie
best_movie = max(scores, key=scores.get)

print("\nBest recommendation:")
print(f"{best_movie}: {scores[best_movie]:.6f}")

# Expected analytical results
expected_norm = np.sqrt(93)

expected_scores = {
    "Action Movie": 84 / (np.sqrt(93) * np.sqrt(86)),
    "Comedy Movie": 66 / (np.sqrt(93) * np.sqrt(146)),
    "Drama Movie": 90 / (np.sqrt(93) * np.sqrt(89))
}

# Verify the results
print("\nVerification:")

print("User norm:", np.isclose(user_norm, expected_norm))

for name in movies:
    print(name + ":", np.isclose(scores[name], expected_scores[name]))

print("Best movie:", best_movie == "Drama Movie")
