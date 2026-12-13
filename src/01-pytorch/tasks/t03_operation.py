import torch

def add_tensor():
    print("\n----- 14. TENSOR ADDITION ELEMENT BY ELEMENT -----\n")
    tensor_x = torch.tensor([1, 2, 3])
    tensor_y = torch.tensor([4, 5, 6])
    
    res = tensor_x + tensor_y
    # res = tensor_x.add(tensor_y)
    
    assert torch.equal(res, torch.tensor([5, 7, 9]))
    print(f"{tensor_x} + {tensor_y} = {res}")
    
def scale_tensor():
    print("\n----- 15. SCALE TENSOR BY A VALUE -----\n")
    tensor = torch.tensor([2, 4, 6])
    x = 3
    
    res = x * tensor
    # res = tensor * x
    # res = torch.mul(x, tensor)
    # res = tensor.mul(x)
    
    assert torch.equal(res, torch.tensor([6, 12, 18]))
    print(f"{x} * {tensor} = {res}")
    
def element_wise_mul():
    print("\n----- 16. TENSOR MULTIPLICATION ELEMENT BY ELEMENT -----\n")
    tensor_x = torch.tensor([1, 2, 3])
    tensor_y = torch.tensor([4, 5, 6])
    
    res = tensor_x * tensor_y
    # res = tensor_y * tensor_x
    # res = tensor_x.mul(tensor_y)
    # res = torch.mul(tensor_x, tensor_y)
    
    assert torch.equal(res, torch.tensor([4, 10, 18]))
    print(f"{tensor_x} * {tensor_y} = {res}")
    
def sum_and_mean():
    print("\n----- 17. TENSOR SUM AND MEAN -----\n")
    tensor = torch.tensor([2.0, 4.0, 6.0, 8.0])
    
    tensor_sum = torch.sum(tensor)
    tensor_sum = tensor.sum()
    
    assert torch.eq(tensor_sum, torch.tensor(20))
    print(f"{tensor} sum  = {tensor_sum}")
    
    tensor_mean = torch.mean(tensor)
    
    assert torch.equal(tensor_mean, torch.tensor(5))
    print(f"{tensor} mean = {tensor_mean}")

def compare_tensor():
    print("\n----- 18. COMPARE ELEMENT -----\n")
    tensor = torch.tensor([1, 4, 2, 5])
    
    res = tensor > 3
    # res = torch.gt(tensor, 3)
    # res = tensor.gt(3)
    print(res)
    
def extract_values():
    print("\n----- 19. EXTRACT VALUES -----\n")
    tensor = torch.tensor([1, 4, 2, 5])
    
    # mask = tensor > 3
    # res = tensor[mask]
    
    res = torch.masked_select(tensor, tensor > 3)
    print(res)
    
def compare_tensor():
    print("\n----- 20. COMPARE TENSORS -----\n")
    tensor_x = torch.tensor([1, 2, 3])
    tensor_y = torch.tensor([1, 0, 3])
    
    print(torch.eq(tensor_x, tensor_y))
    print(torch.equal(tensor_x, tensor_y))
    print(tensor_x == tensor_y)
        
def compare_float_tensor():
    print("\n----- 21. COMPARE FLOATING POINTS USING PYTORCH -----\n")
    tensor_a = torch.tensor(0.1 + 0.2, dtype=torch.float64)
    tensor_b = torch.tensor(0.3, dtype=torch.float64)
    
    print(f"a = {tensor_a}\nb = {tensor_b}")
    
    print(torch.equal(tensor_a, tensor_b))
    print(torch.eq(tensor_a, tensor_b))
    
    print(torch.allclose(tensor_a, tensor_b))
    print(torch.isclose(tensor_a, tensor_b))
    

if __name__ == "__main__":
    add_tensor()
    scale_tensor()
    element_wise_mul()
    sum_and_mean()
    compare_tensor()
    extract_values()
    compare_tensor()
    compare_float_tensor()