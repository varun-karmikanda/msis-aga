import torch

def reshape_tensor():
    print("\n----- 22. RESHAPE A TENSOR -----\n")
    tensor = torch.arange(12)
    assert tensor.shape == (12,)
    print(tensor.shape)
    
    reshaped_tensor = tensor.reshape([3, 4])
    assert reshaped_tensor.shape == (3, 4)
    print(reshaped_tensor)
    
def transpose_tensor():
    print("\n----- 23. TRANSPOSE SHAPE -----\n")
    tensor = torch.randint(0, 10, (2, 3))
    assert tensor.shape == (2, 3)
    print(tensor)
    
    transposed_tensor = tensor.T
    assert transposed_tensor.shape == (3, 2)
    print(transposed_tensor)
    
def sum_mean_per_dim():
    print("\n----- 24. SUM AND MEAN PER ROW AND COLUMN -----\n")
    tensor = torch.tensor([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])

    sum_per_row = torch.sum(tensor, dim=1)
    assert torch.equal(sum_per_row, torch.tensor([6, 15]))
    print(sum_per_row)
    
    mean_per_column = torch.mean(tensor, dim=0)
    assert torch.equal(mean_per_column, torch.tensor([2.5, 3.5, 4.5]))
    print(mean_per_column)

def add_tensor():
    print("\n----- 25. ADDING TENSOR TO ALL ROWS -----\n")
    tensor = torch.tensor([[1, 2, 3], [4, 5, 6]])
    x = torch.tensor([10, 20, 30])
    
    res = tensor + x
    print(res)
    
    """
    Align shape on right
    tensor -> (2, 3)
    x -> (3,) -> (1, 3)
    x = [[10, 20, 30]]
    and then add to all the rows
    """

if __name__ == "__main__":
    reshape_tensor()
    transpose_tensor()
    sum_mean_per_dim()
    add_tensor()