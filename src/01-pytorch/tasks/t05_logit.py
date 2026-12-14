import torch

def logits_tensor():
    print("\n----- 26. LOGITS TENSOR -----\n")

    logit = torch.tensor([2, 1, 0], dtype=torch.float32)
    print(logit)

    highest_score = torch.max(logit)
    predicted_class = torch.argmax(logit)

    print(f"Highest score: {highest_score}")
    print(f"Class: {predicted_class}")

    score, cls = torch.max(logit, dim=0)
    print(f"Highest score: {score}")
    print(f"Class: {cls}")

def softmax_on_logits():
    print("\n----- 27. SOFTMAX OF LOGITS -----\n")
    
    logit = torch.tensor([2, 1, 0], dtype=torch.float32)
    print(logit)

    q = torch.softmax(logit, dim=0)
    print(f"Probabilities = {q}")

    sum = torch.sum(q)
    assert torch.equal(sum, torch.tensor(1))
    print(f"Sum = {sum}")

def largest_logit_and_probability():
    print("\n----- 28. INDES OF LARGEST LOGIT AND LARGEST SOFMAX PROBABILTY -----\n")
    logit = torch.tensor([2, 1, 0], dtype=torch.float32)
    q = torch.softmax(logit, dim=0)

    index_largest_logit = torch.argmax(logit)
    index_largest_probability = torch.argmax(q)

    assert index_largest_logit == index_largest_probability
    # The index of the largest logit and the largest probability is same

def logits_probability_2x3():
    print("\n----- 29. 2x3 LOGITS PROBABILITY -----\n")
    torch.manual_seed(42)
    logits = torch.randint(0, 3, (2, 3), dtype=torch.float32)
    q = torch.softmax(logits, dim=1)
    sum = torch.sum(q, dim=1)

    assert torch.allclose(sum, torch.tensor([1, 1], dtype=torch.float32))
    print(logits)
    print(q)
    print(sum)

def softmax_after_shift():
    print("\n----- 29. SOFTMAX BEFORE AND AFTER SHIFTING  -----\n")
    logit = torch.tensor([2, 1, 0], dtype=torch.float32)
    q = torch.softmax(logit, dim=0)

    shifted_logit = 100 + logit
    shifted_q = torch.softmax(shifted_logit, dim=0)

    print(q - shifted_q)
    # assert 
    print(logit)
    print(q) 
    print(shifted_logit)
    print(shifted_q)

    # Observed an identiocal probability distribution
    

if __name__ == "__main__":
    logits_tensor()
    softmax_on_logits()
    largest_logit_and_probability()
    logits_probability_2x3()
    softmax_after_shift()