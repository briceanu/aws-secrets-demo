# FastAPI AWS Secrets Manager Example

A simple FastAPI application demonstrating how to securely retrieve and use secrets stored in **AWS Secrets Manager**.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Running the App](#running-the-app)
- [API Endpoints](#api-endpoints)
- [Security Notes](#security-notes)
- [License](#license)

---

## Overview

This application fetches secrets stored in AWS Secrets Manager using **Boto3** and exposes them through a FastAPI endpoint. It demonstrates:

- Connecting to AWS Secrets Manager from Python
- Loading and parsing JSON secrets
- Logging and returning secrets in a FastAPI API

---

## Features

- Retrieves secrets from AWS Secrets Manager.
- Parses secret values stored in JSON format.
- Exposes a simple API endpoint `/secrets-info` to return secret data.
- Logs secret values using a custom logger.

---

## Prerequisites

- Python 3.13+
- Docker (optional, if running in containers)
- AWS account with Secrets Manager access
- Proper IAM role or AWS credentials configured for the environment

---

## Setup

1. Clone the repository:

```bash
git clone <your-repo-url>
cd <repository-folder>
