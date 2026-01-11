# Zilliant Nexus Test

Test repository for Backline's Nexus PyPI integration.

## Purpose

This repository contains a Python application with:
- Vulnerable public packages (for testing SCA remediation)
- Private package from Nexus (`zilliant-internal-utils`)
- Flask web application that uses all packages

## Requirements

- Nexus Repository running with PyPI group repository
- `zilliant-internal-utils` package deployed to Nexus

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
python app.py
```
