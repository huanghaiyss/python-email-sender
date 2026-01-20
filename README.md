# Python Email Sender

A simple Python project that sends email using Gmail SMTP and app password.

## Requirements

- Python 3.10+
- Gmail account with:
  - 2-step verification enabled
  - App password generated

## Setup

1. Clone the repo:

```bash
git clone https://github.com/huanghaiyss/python-email-sender.git
cd python-email-sender

2. Install dependencies:

```bash
pip install -r requirements.txt

3. Copy .env.example to .env:

```bash
cp .env.example .env

4. Fill in your app password in .env

## Usage

Run with uv:
``` bash
uv run src/__main__.pyuv 
run -m python_email_sender

Or run directly:

``` bash
python src/__main__.py