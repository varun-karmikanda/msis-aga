import torch 

def one_d_tensor():
    print("\n----- 1. 1D TENSOR -----\n")
    tensor_1d = torch.tensor([2, 4, 6, 8])
    print(tensor_1d)
    assert tensor_1d.shape == (4,)
    print(tensor_1d.shape)
    
def zeros_tensor_int():
    print("\n----- 2. ZEROS INT TENSOR -----\n")
    zeros_int = torch.zeros((3, 4), dtype=torch.int64)
    print(zeros_int)
    assert zeros_int.shape == (3, 4)
    print(zeros_int.shape)
    
def zeros_tensor_float():
    print("\n----- 3. ZEROS FLOAT TENSOR -----\n")
    zeros_float = torch.zeros((2, 3), dtype=torch.float32)
    print(zeros_float)
    assert zeros_float.shape == (2, 3)
    print(zeros_float.shape)
    
def range_tensor():
    print("\n----- 4. RANGE TENSOR -----\n")
    ranged_tensor = torch.arange(10)
    print(ranged_tensor)
    assert ranged_tensor.shape == (10,)
    print(ranged_tensor.shape)

def evenly_spaced_tensor():
    print("\n----- 5. EVENLY SPACED TENSOR -----\n")
    spaced_tensor = torch.linspace(0, 1, steps=5)
    print(spaced_tensor)
    assert spaced_tensor.shape == (5,)
    print(spaced_tensor.shape)
    
def random_value_tensor():
    print("\n----- 6. RANDOM VALUE TENSOR -----\n")
    
    torch.manual_seed(67)
    
    random_tensor = torch.rand(2, 3)
    print(random_tensor)
    assert random_tensor.shape == (2, 3)
    print(random_tensor.shape)
    # Same value for a particular seed value
    
def two_d_tensor():
    print("\n----- 7. 2D TENSOR -----\n")
    tensor_2d = torch.tensor([[1, 2], [3, 4], [5, 6]])
    print(tensor_2d)
    assert tensor_2d.shape == (3, 2)
    print(f"Shape: {tensor_2d.shape}")
    assert tensor_2d.numel() == 6
    print(f"Number of elements: {tensor_2d.numel()}")
    print(f"Datatype: {tensor_2d.dtype}")
    
    
    
    
if __name__ == "__main__":
    one_d_tensor()
    zeros_tensor_int()
    zeros_tensor_float()
    range_tensor()
    evenly_spaced_tensor()
    random_value_tensor()
    two_d_tensor()