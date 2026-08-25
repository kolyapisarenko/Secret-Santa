import random

def secret_santa_algorithm(participants):
    random.shuffle(participants)
    result = []
    for i in range(len(participants) - 1):
        giver = participants[i]
        receiver = participants[i + 1]
        result.append((giver, receiver))
    result.append((participants[-1], participants[0]))
    return result
