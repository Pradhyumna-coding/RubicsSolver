from .color import *

# General Methods for managing rotation and permutation
def getRoi(l, mask):
    return [l[i] for i in mask]   

def replaceRoi(l, mask, newRoi):
    l=list(l)
    for i,listIndex in enumerate(mask):
        l[listIndex] = newRoi[i]

    return l