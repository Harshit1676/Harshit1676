![Harshit Pandey | Software Engineering and Applied AI](assets/profile-header.svg)

I’m a Computer Science and Engineering student at Lovely Professional University. I build APIs, dashboards, and review tools that make machine learning useful.

**[Visit my portfolio ↗](https://harshit-pandey-portfolio.vercel.app/)** · **[Résumé and career timeline ↗](https://harshit-pandey-portfolio.vercel.app/#resume)**

I’m open to contributing to real-world software and applied AI projects. **[Pitch a project idea](https://harshit-pandey-portfolio.vercel.app/#contact)** if you’d like to collaborate.

**[Flagship](#smartomnisentinel) · [Project explorer](#project-explorer) · [Skill build-out](#skill-build-out) · [Tech stack](#tech-stack) · [GitHub activity](#github-statistics) · [LinkedIn](https://www.linkedin.com/in/harshitpandey1676/)**

## SmartOmniSentinel

**FLAGSHIP PROJECT · COMPUTER VISION**

A video review system that flags possible fights. An operator sees the evidence clip and decides whether to confirm or dismiss the incident.

**[Explore the repository](https://github.com/Harshit1676/SmartOmniSentinel)** · [Windows setup](https://github.com/Harshit1676/SmartOmniSentinel/blob/main/LOCAL_SETUP.md)

<details>
<summary><strong>▶ Follow a clip through the system</strong></summary>

```mermaid
flowchart LR
    V["Video"] --> P["Pose and tracking"]
    P --> M["Sequence classification"]
    M --> R["Operator reviews clip"]
```

YOLOv8 Pose extracts keypoints, ByteTrack follows people across frames, and a PyTorch GRU scores the sequence. The FastAPI dashboard gives the operator a clip to review and records the decision in PostgreSQL.

</details>

<details>
<summary><strong>▶ See why a person makes the final call</strong></summary>

A flagged clip is a suggestion, not a confirmed incident. The dashboard keeps confirmation and dismissal separate from the model’s prediction so the operator can reject a false alert. [Read the engineering review](https://github.com/Harshit1676/SmartOmniSentinel/blob/main/PROJECT_REVIEW.md) for the demo’s limitations.

</details>

## Project explorer

Expand a project to see what it does and where to start.

<details>
<summary><strong>Adaptive AI Tutor</strong> · Chat with study notes</summary>

Upload a document, ask a question, and use the citation to check the original page. The app also generates quizzes and tracks progress.

**Try this:** Upload a short set of notes, ask a question about a specific passage, and check the cited page against the answer.

`Next.js` `FastAPI` `Qdrant` · **[Source and setup](https://github.com/Harshit1676/adaptive-ai-tutor)**

</details>

<details>
<summary><strong>OpsPilot AI</strong> · Investigate a simulated service failure</summary>

The dashboard collects evidence, lets an operator approve a proposed repair, and runs a fresh health check to verify recovery.

**Try this:** Start an investigation in deterministic mode, then compare the evidence, repair receipt, and final health check.

`Python` `FastAPI` `MCP` `SQLite` · **[Classroom walkthrough](https://github.com/Harshit1676/opspilot-ai/blob/main/docs/CLASSROOM_DEMO.md)** · [Source](https://github.com/Harshit1676/opspilot-ai)

</details>

<details>
<summary><strong>CropHealthAI</strong> · Inspect a crop image prediction</summary>

An EfficientNetB0 classifier identifies crop diseases and pests. The Streamlit interface displays the result alongside the risk assessment.

`TensorFlow` `EfficientNetB0` `Streamlit` · **[Source](https://github.com/Harshit1676/CropHealthAI)**

</details>

<details>
<summary><strong>ML Playground</strong> · Compare model training runs</summary>

Change the training settings and see how a linear regression model responds.

**Try this:** Use the same dataset seed for two runs, change only the learning rate, and compare the loss curves.

`React` `TypeScript` `FastAPI` · **[Source and setup](https://github.com/Harshit1676/ml-playground)**

</details>

## Skill build-out

| Track | Progress |
| :--- | :--- |
| **ML fundamentals** · NumPy, scikit-learn, PyTorch | `██████████` Foundations applied |
| **Full-stack** · Next.js, TypeScript, FastAPI, PostgreSQL | `████████░░` Built end to end |
| **Computer vision** · [SmartOmniSentinel](https://github.com/Harshit1676/SmartOmniSentinel) | `████████░░` Built and evaluated |
| **RAG & LLM apps** · [Adaptive AI Tutor](https://github.com/Harshit1676/adaptive-ai-tutor) | `███████░░░` Built and iterating |
| **DSA in C++** · [Priority Task Scheduler](https://github.com/Harshit1676/DSA_TASK_SCHEDULER) | `██████░░░░` Ongoing practice |
| **DevOps & reliability** · [OpsPilot AI](https://github.com/Harshit1676/opspilot-ai) | `████░░░░░░` Building depth |

<sub>Bars indicate stages; they’re not percentages of mastery.</sub>

## Tech stack

### Programming languages

![C++, Python, Java, SQL, TypeScript](assets/stack-languages.svg)

### Web frameworks and libraries

![FastAPI, React, Next.js, Tailwind CSS](assets/stack-frameworks.svg)

### Databases and tools

![PostgreSQL, SQLite, Qdrant, Docker, GitHub Actions](assets/stack-data.svg)

### AI and machine learning

![PyTorch, TensorFlow, scikit-learn, OpenCV, NumPy](assets/stack-ml.svg)

Interested in software engineering and applied AI internships. **[Connect on LinkedIn](https://www.linkedin.com/in/harshitpandey1676/)** · [Browse all repositories](https://github.com/Harshit1676?tab=repositories)

## GitHub statistics

[![Harshit’s public GitHub contribution totals, repository count, and monthly activity](assets/github-stats.svg)](https://github.com/Harshit1676?tab=overview#contribution-graph)

## Contribution activity

[![Animated trail over Harshit’s GitHub contribution calendar](assets/contribution-trail.svg)](https://github.com/Harshit1676?tab=overview#contribution-graph)

<sub>Refreshed daily from the contributions shown on my public GitHub profile.</sub>

![From problem to prototype to tested software](assets/profile-footer.svg)
