---
title: CodeLlama Coding Assistant
emoji: 🦙
colorFrom: indigo
colorTo: blue
sdk: streamlit
sdk_version: "1.32.0"
app_file: app.py
pinned: false
license: mit
---

# 🦙 CodeLlama Coding Assistant

An AI-powered coding assistant built with **CodeLlama 7B** and deployed on both **Streamlit Cloud** and **Hugging Face Spaces**.

---

## Features

| Task | Description |
|------|-------------|
| **Generate Code** | Describe a task, get Python code |
| **Explain Code** | Paste code, get a plain-English walkthrough |
| **Debug Code** | Paste buggy code, get fixes with explanations |
| **Optimize Code** | Improve performance, style, and readability |

---

## Deployment

### Task 1 — Streamlit Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**
3. Select repo → set **Main file path** to `app.py`
4. Under **Advanced → Secrets**, add:
   ```toml
   HF_TOKEN = "hf_your_token_here"
   ```
5. Click **Deploy** — live URL provided instantly

### Task 2 — Hugging Face Spaces

1. Go to [huggingface.co/spaces](https://huggingface.co/spaces) → **Create new Space**
2. Choose **Streamlit** SDK
3. Connect your GitHub repo OR upload files directly
4. Under **Settings → Repository secrets**, add:
   ```
   HF_TOKEN = hf_your_token_here
   ```
5. The Space builds automatically — the YAML header above configures everything

---

## Local Development

```bash
pip install -r requirements.txt
export HF_TOKEN="hf_your_token_here"
streamlit run app.py
```

---

## Getting a HuggingFace Token

1. Sign up at [huggingface.co](https://huggingface.co)
2. Go to **Settings → Access Tokens** → create a **Read** token
3. Request access to `codellama/CodeLlama-7b-Instruct-hf` (free, instant)

---

## Task 3 — Platform Comparison

### Streamlit Cloud vs Hugging Face Spaces

| Factor | Streamlit Cloud | Hugging Face Spaces |
|--------|----------------|---------------------|
| Best for | Streamlit apps | ML/AI apps (any SDK) |
| Free tier | 1 public app | Unlimited public Spaces |
| SDK support | Streamlit only | Streamlit, Gradio, Docker |
| GPU support | No | Yes (paid) |
| ML model hub | No | Yes (built-in) |
| Cold start | ~5–10 sec | ~10–30 sec |
| Community | General devs | ML/AI community |
| Secrets | Built-in | Built-in |

### Pros & Cons

**Streamlit Cloud**
- Pros: Simplest deployment, instant GitHub redeploy, clean URLs
- Cons: Streamlit only, no GPU, limited free tier (1 private app)

**Hugging Face Spaces**
- Pros: Native ML ecosystem, GPU available, supports Streamlit + Gradio + Docker
- Cons: Slower cold starts, less polished for non-ML apps

### When to Use Which

| Scenario | Use |
|----------|-----|
| Quick Streamlit demo for general audience | Streamlit Cloud |
| ML model showcase or research demo | HF Spaces |
| Need GPU for inference | HF Spaces (paid GPU) |
| Want ML community discovery | HF Spaces |
| Fastest GitHub CI/CD | Streamlit Cloud |
| Building a Gradio interface | HF Spaces |

---

## Project Files

```
GenAI-Task39-YourName/
├── app.py           # Streamlit app (works on both platforms)
├── requirements.txt # Python dependencies
└── README.md        # This file (also configures HF Spaces via YAML header)
```

*Assignment 39 — GenAI App Deployment*
