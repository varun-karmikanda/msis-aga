import torch

def three_d_tensor():
    print("\n----- 8. 3D TENSOR -----\n")
    tensor_3d = torch.tensor([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
    print(tensor_3d)
    # Shape (batch, row, column)
    assert tensor_3d.shape == (2, 2, 3)
    print(tensor_3d.shape)
    
def access_tensor_element():
    print("\n----- 9. ACCESS TENSOR BY INDEX -----\n")
    tensor = torch.tensor([10, 20, 30, 40, 50])
    assert tensor[3] == 40
    print(tensor[3])
    assert torch.index_select(tensor, dim=0, index=torch.tensor([3])) == 40
    
def access_even_index_element():
    print("\n----- 10. ACCESS EVEN INDEX OF TENSOR -----\n")
    tensor_range = torch.arange(10)
    print(tensor_range)
    # [start : stop : step]
    print(tensor_range[:: 2])
    
def extract_row():
    print("\n----- 11. EXTRACT ROW OF 2D TENSOR -----\n")
    tensor = torch.tensor([[1, 2, 3], [4, 5, 6]])
    assert torch.equal(tensor[1, :], torch.tensor([4, 5, 6]))
    print(tensor[1, :])
    
def extract_column():
    print("\n----- 12. EXTRACT COLUMN OF 2D TENSOR -----\n")
    tensor = torch.tensor([[1, 2, 3], [4, 5, 6]])
    assert torch.equal(tensor[:, 1], torch.tensor([2, 5]))
    print(tensor[:, 1])
    
def change_tensor_center(size, dtype=torch.float32):
    print("\n----- 13. CHANGE CENTER ELEMENT OF TENSOR -----\n")
    tensor = torch.ones((size, size), dtype=dtype)
    print(tensor)
    center = size // 2
    tensor[center, center] = 67
    print(tensor)
    


if __name__ == "__main__":
    three_d_tensor()
    access_tensor_element()
    access_even_index_element()
    extract_row()
    extract_column()
    change_tensor_center(3, torch.int64)