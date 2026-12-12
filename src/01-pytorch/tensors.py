import torch

def tensors():
    print("\n----- TENSORS -----\n")
    tensor_0d = torch.tensor(67)
    print(tensor_0d)
    
    tensor_1d = torch.tensor([67, 51, 63])
    print(tensor_1d)
    
    tensor_2d = torch.tensor([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(tensor_2d)
    
    tensor_3d = torch.tensor([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    print(tensor_3d)
    
    tensor_4d = torch.tensor([[[[1, 2], [3, 4]], [[5, 6], [7, 8]]], [[[9, 10], [11, 12]], [[13, 14], [15, 16]]]])
    print(tensor_4d)
    
def tensor_types():
    print("\n----- TENSOR TYPES -----\n")
    tensor_1 = torch.tensor([67, 51, 63])
    print(tensor_1.dtype)
    
    tensor_2 = torch.tensor([99.67, 75.67, 41.67])
    print(tensor_2.dtype)
    
def tensor_operations():
    print("\n----- TENSOR OPERATIONS -----\n")
    tensor = torch.tensor([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
    print(tensor)
    print(tensor.shape)
    
    reshaped = tensor.reshape(6, 2)
    print(reshaped)
    print(reshaped.shape)
    
    view = tensor.view(2, 6)
    print(view)
    print(view.shape)
    
    transpose_2d = tensor.T
    print(transpose_2d)
    print(transpose_2d.shape)
    
    matmul = tensor.matmul(transpose_2d)
    print(matmul)
    print(matmul.shape)
    
def three_d_tensor():
    tensor_3d = torch.tensor([[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]], [[13, 14, 15], [16, 17, 18], [19, 20, 21], [22, 23, 24]]])
    print(tensor_3d)
    print(tensor_3d.shape)
    assert tensor_3d.numel() == 24
    
def access_tensor_data():
    tensor = torch.tensor([[10, 20, 30, 40], [50, 60, 70, 80]])
    assert tensor.shape == (2, 4)
    
    # torch.select(): Pick the values of the given dimension
    assert torch.equal(torch.select(tensor, dim=0, index=0), torch.tensor([10, 20, 30, 40]))
    assert torch.equal(torch.select(tensor, dim=1, index=3), torch.tensor([40, 80]))
    
    # torch.index_select(): Pick multiple index across same dimension
    assert torch.equal(torch.index_select(tensor, dim=0, index=torch.tensor([1,0])), torch.tensor([[50, 60, 70, 80], [10, 20, 30, 40]]))
    
    assert torch.equal(torch.index_select(tensor, dim=1, index=torch.tensor([2, 0])), torch.tensor([[30, 10], [70, 50]]))
    
    # torch.gather(): Pick different index per dimension
    assert torch.equal(torch.gather(tensor, dim=0, index=torch.tensor([[1, 0, 0], [0, 1, 0]])), torch.tensor([[50, 20, 30], [10, 60, 30]]))
    
    assert torch.equal(torch.gather(tensor, dim=1, index=torch.tensor([[2, 1], [3, 0]])), torch.tensor([[30, 20], [80, 50]]))

if __name__ == "__main__":
    tensors()
    tensor_types()
    tensor_operations()
    three_d_tensor()
    access_tensor_data()