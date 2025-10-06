import torch
import numpy as np

print("NumPy version:", np.__version__)
print("Torch version:", torch.__version__)

# Create a torch tensor
tensor = torch.tensor([1.0, 2.0, 3.0])
print("Torch tensor:", tensor)

# Convert to NumPy
array = tensor.numpy()
print("Converted to NumPy:", array)

# Convert back to torch
tensor2 = torch.from_numpy(array)
print("Back to Torch:", tensor2)

# Confirm values match
assert np.allclose(tensor.numpy(), tensor2.numpy()), "Mismatch in round-trip conversion"

print("✅ Torch and NumPy are working together correctly!")
