# 🛡️ AgentWatch

**A small Python tool that audits an AI agent's config and gives it a risk score out of 100.**

AI agents get tools, permissions and API keys. If these are set up carelessly, an agent can delete data, leak a secret key, or be open to anyone on the internet. **AgentWatch** reads an agent's config file, finds these problems, scores the agent, suggests fixes and writes an easy HTML report.

⚠️ All data in this project is **fake**. No real keys, no real agents.

---

## 😱 The problem

Imagine a support chatbot that:

- can **delete every customer order**
- has **admin access** to everything
- keeps its **secret key written in a file**
- is **open to anyone** on the internet, with no login

AgentWatch finds problems like these **before** they cause damage.

---

## 🔍 What it checks

1. **Risky permissions**: flags powerful permissions like `admin_access` and `delete_orders` (least privilege: give an agent only what it needs)
2. **Exposed secrets**: finds API keys written directly in the config file
3. **Public access**: warns if the agent is public and needs no login
4. **Risk score**: starts at 100 and loses points for every problem
5. **Fix suggestions**: tells you what to change for each problem
6. **Prompt injection test**: checks if a fake agent can be tricked into ignoring its rules
7. **HTML report**: saves a colour coded report as `report.html`

---

## 🚦 Score colours

| Score | Colour | Meaning |
|-------|--------|---------|
| 70 to 100 | 🟢 **Green** | Looks safe |
| 40 to 69 | 🟠 **Orange** | Some problems to fix |
| Below 40 | 🔴 **Red** | Dangerous setup |

---

## 🧪 Three test agents

| File | Agent | Score | What is wrong |
|------|-------|-------|---------------|
| `sample_config.json` | support-bot | 🔴 **0 / 100** | admin access, delete permission, key in file, public with no login |
| `medium_config.json` | medium-bot | 🟠 **50 / 100** | delete permission, public agent |
| `safe_config.json` | safe-bot | 🟢 **100 / 100** | nothing wrong: read only, key kept safely outside the file |

---

### 🔴 Red: support-bot (0 / 100)

![Red report](red_report.png)

### 🟠 Orange: medium-bot (50 / 100)

![Orange report](orange_report.png)

### 🟢 Green: safe-bot (100 / 100)

![Green report](green_report.png)

---

## ▶️ How to run

1. Install **Python 3**
2. Download this project and keep all files in one folder
3. Run in the terminal: `python agent.py`
4. Open `report.html` in your browser

To test a different agent, change the config file name inside `agent.py`.

---

## 📚 What I learned

I am a student starting in cloud security, and I **typed all of this code myself**. Building it taught me:

- Why **least privilege** matters
- Why **secrets should never be stored in files**
- How to turn simple checks into a **score and a report**

---

## 🔮 Next steps

- [ ] More checks, such as network access and logging
- [ ] Scanning many agents in one run
- [ ] Real config formats

---

## 👩‍💻 Author

**Neha Shivhare**, learning cloud security. Open to an on-site internship.
