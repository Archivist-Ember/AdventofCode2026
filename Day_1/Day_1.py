"""
Title: AoC 26 Day 1 - Count and Sum
Author: Ember
Date: 01/12/2026

Part 1:
    Identify the three most common IDs in the list Day_1_input and multiply them together
"""
import numpy as np

f = np.loadtxt("Day_1_input",dtype=int) #Load text as an array of ints
uq, counts = np.unique(f, return_counts=True) # find every unique value and their number
ind = np.argsort(counts,descending=True)
Val = np.prod(uq[ind[0:3]])

print(uq[ind[0:3]],'multiplied gives:',Val)

"""
Part 2:
    Identify the three least common IDs in the list Day_1_input and multiply them together
"""

Val = np.prod(uq[ind[-3:]])

print(uq[ind[-3:]],'multiplied gives:',Val)