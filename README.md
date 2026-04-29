# Neural Network XOR Example

## 📌 Overview

This project implements a simple neural network using TensorFlow/Keras to solve the classic XOR problem, a well-known example of a non-linearly separable task in machine learning.

## 🧠 Functionality

The program:

* Defines a small dataset representing the XOR logic
* Builds a feedforward neural network with one hidden layer
* Uses non-linear activation functions to learn complex patterns
* Trains the model using Stochastic Gradient Descent (SGD)
* Predicts outputs based on the learned XOR relationship

## ⚙️ Model Details

* Input: 2 features
* Hidden Layer: Fully connected with non-linear activation
* Output: Single neuron with sigmoid activation
* Loss Function: Mean Squared Error
* Optimizer: SGD

## 📈 Expected Behavior

After training, the model approximates the XOR function:

```text
Input:  [0,0] → Output ≈ 0
Input:  [0,1] → Output ≈ 1
Input:  [1,0] → Output ≈ 1
Input:  [1,1] → Output ≈ 0
```

## 🎯 Purpose

This project demonstrates:

* Understanding of neural network fundamentals
* Ability to model non-linear relationships
* Practical use of TensorFlow/Keras for supervised learning

---
