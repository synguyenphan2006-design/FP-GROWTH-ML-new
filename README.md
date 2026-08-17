# FP-Growth Supermarket Recommendation System

A supermarket product recommendation system based on the **FP-Growth algorithm** and **Association Rule Mining**.

The system analyzes historical supermarket transaction data to discover frequent itemsets and association rules. Based on these rules, the system recommends products that are frequently purchased together with the products currently selected by the user.

The project also includes a web-based demonstration built with **Flask**.

---

## 1. Project Overview

Market Basket Analysis is a data mining technique used to discover relationships between products purchased by customers.

In this project, the **FP-Growth algorithm** is implemented to discover frequent itemsets without using external machine learning libraries such as Scikit-learn.

The discovered frequent itemsets are then used to generate association rules based on:

- Support
- Confidence
- Lift

The recommendation system uses these association rules to suggest additional products to customers.

### Example

If customers frequently purchase:

```text
PINK REGENCY TEACUP AND SAUCER
GREEN REGENCY TEACUP AND SAUCER