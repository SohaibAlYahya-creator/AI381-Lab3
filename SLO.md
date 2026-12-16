# AI381 Lab 5 - Service Level Objective

## Service
Churn Prediction API

## Service Level Indicator (SLI)
The proportion of prediction requests completed
within 250 milliseconds.

## Service Level Objective (SLO)
At least 95% of prediction requests must complete
within 250 milliseconds over a rolling 5-minute window.

## Error Budget
5% of prediction requests may exceed 250 milliseconds.

## Alert
An alert is triggered when the proportion of requests
meeting the latency objective falls below 95% for
2 consecutive minutes while traffic is present.

## Justification
Low latency is important for real-time machine learning
predictions and maintaining a responsive user experience.
