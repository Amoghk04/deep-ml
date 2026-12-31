import numpy as np

def normalize(batch):
    # batch: a list of examples, each a list of one layer's outputs
    # return the batch rescaled to a standard size, same shape
    for i in range(len(batch)):
        mean = np.mean(batch[i])
        std = np.std(batch[i])
        batch[i] = (batch[i] - mean) / std
    return batch
