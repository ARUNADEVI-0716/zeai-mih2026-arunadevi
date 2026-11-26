# Day 4 – Deep Learning and Generative AI

Today I worked on neural networks and learned how they differ
from traditional machine learning models. I also explored
prompt engineering and how to verify answers using source
evidence.

## Neural Networks

I learned about the Multilayer Perceptron (MLP) classifier.
The neural network we used had two input features, two hidden
layers with 8 and 4 neurons, and an output layer for
classification.

Instead of preparing the dataset again, I reused the Day 3
dataset, splits and preprocessing pipeline.

I understood that the learning rate determines how much the
model updates its weights during training.

I tried two learning rates:

| Learning Rate | Iterations | Development Macro-F1 |
|---|---:|---:|
| 0.001 | 200 | 0.6473 |
| 0.01 | 116 | 0.6664 |

Initially, I thought the convergence warning was an error.
Later, I understood that it occurred because the model
reached the maximum limit of 200 iterations before
convergence.

From the loss graph, I noticed that the model with a learning
rate of 0.001 was learning slowly, whereas the model with
0.01 reduced its loss much faster.

I selected 0.01 because it gave a better development
Macro-F1 score.

## Comparing Logistic Regression and Neural Network

I compared yesterday's Logistic Regression model with
today's neural network using the same 72 final test records.

| Model | Accuracy | Macro-F1 |
|---|---:|---:|
| Logistic Regression | 66.67% | 0.6656 |
| Neural Network | 80.56% | 0.8050 |

The neural network correctly predicted 58 records, while
Logistic Regression correctly predicted 48 records.

I understood why both models should be tested using the
same records. Otherwise, the comparison would not be fair.

One interesting observation was record ID 21.

- Actual label: 1
- Logistic Regression prediction: 1
- Neural Network prediction: 0
- Logistic prediction probability: 55.10%
- Neural prediction probability: 70.31%

Even though the neural network had a higher prediction
probability, its answer was wrong.

From this, I understood that a model being more confident
does not necessarily mean its prediction is correct.

I also learned that two models can agree on a prediction
and still be wrong.

## Generative AI and Prompt Engineering

I learned that a prompt can contain three main parts:

- Instruction
- Context
- Question

We used two evidence cards containing invoice details and
compared two different prompt instructions.

The first prompt asked for an answer with a citation.
The second prompt was more specific and asked for the
exact value, along with an instruction to return
"Insufficient evidence" if the information was unavailable.

The candidate responses were:

- Prompt A: Wednesday [P01]
- Prompt B: Friday [P01]
- Unsupported question: Insufficient evidence

Wednesday was the invoice issue date, not the due date.
Even though Prompt A cited the correct card, its answer
was incorrect.

This helped me understand that having a citation alone
does not make an answer reliable.

The exercise was done in offline mode using provided
candidate responses rather than running a live language
model.

## Evidence Review

I manually checked each response against the evidence
cards and their source locations.

While reviewing an answer, I should check whether:

- It answers the actual question.
- The information is present in the source.
- The cited card is correct.
- The exact supporting words can be found.

If the information is not available, it is better to
return "Insufficient evidence" instead of guessing.

I selected Prompt B based on the reviewed responses and
created a review rule that can be reused in upcoming tasks.

## Other Things I Learned

- How to reuse preprocessing from an existing trained model.
- How to interpret neural network loss curves.
- Difference between training, development and final data.
- How predict_proba() gives class probabilities.
- How to compare individual predictions from two models.
- How to save and reuse trained models using joblib.
- How to construct prompts using source evidence.
- Why factual verification is important in Generative AI.

## Overall Understanding

Today's tasks helped me understand that evaluating a model
is not just about checking its accuracy. We also need to
look at individual errors and understand its predictions.

Similarly, in Generative AI, an answer that looks correct
or contains a citation may still be wrong. It is important
to verify the answer against the actual source.

I completed all four tasks, restarted the notebook kernel
and executed all the cells successfully.
