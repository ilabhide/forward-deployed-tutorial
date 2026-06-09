# Learning Agentic AI

A Python repository dedicated to practicing data processing structures, list manipulations, and dictionary lookups common in AI agent workflows.

## 📋 Overview

This project demonstrates how to safely iterate through a batch dataset structured as a list of dictionaries. It applies a filtering mechanism to check the confidence scores of agentic outputs and isolates low-confidence tasks for immediate manual review.

## 🛠️ Features

* **Data Iteration:** Loops through complex dataset patches structured as list items.
* **Confidence Filtering:** Flags any automated pipeline outputs with a confidence threshold below `0.50`.
* **Targeted Collection:** Extracts specific identifiers (`task_id`) from problematic items into a dedicated review queue.

## 🚀 Getting Started
