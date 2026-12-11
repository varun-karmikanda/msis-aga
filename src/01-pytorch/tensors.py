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

if __name__ == "__main__":
    tensors()
    tensor_types()
    tensor_operations()