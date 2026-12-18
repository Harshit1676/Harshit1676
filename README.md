![Harshit Pandey | Software Engineering and Applied AI](assets/profile-header.svg)

I’m a Computer Science and Engineering student at Lovely Professional University. I build software around machine learning models: APIs that serve predictions, dashboards that make them useful, and workflows that let people review the results.

**[Flagship project](#flagship--smartomnisentinel) · [Other projects](#selected-projects) · [LinkedIn](https://www.linkedin.com/in/harshitpandey1676/)**

## Flagship · SmartOmniSentinel

**A computer vision system that flags possible fights in video for human review.**

The model flags a clip; an operator watches the evidence and decides whether to confirm or dismiss the incident. The FastAPI backend handles clip review and stores incident decisions in PostgreSQL.

```mermaid
flowchart LR
    V["Video"] --> P["Pose and tracking"]
    P --> M["Sequence classification"]
    M --> R["Operator reviews clip"]
```

**Stack:** Python · PyTorch · YOLOv8 Pose · ByteTrack · FastAPI · PostgreSQL · Docker Compose

**[Explore the repository](https://github.com/Harshit1676/SmartOmniSentinel)** · [Windows setup](https://github.com/Harshit1676/SmartOmniSentinel/blob/main/LOCAL_SETUP.md) · [Engineering review](https://github.com/Harshit1676/SmartOmniSentinel/blob/main/PROJECT_REVIEW.md)

## Selected projects

- **[Adaptive AI Tutor](https://github.com/Harshit1676/adaptive-ai-tutor)** · Upload study notes, ask questions, and check the cited page in the original document. Also generates quizzes and tracks progress. `Next.js` `FastAPI` `Qdrant`
- **[OpsPilot AI](https://github.com/Harshit1676/opspilot-ai)** · A local incident-response demo: inspect evidence from a simulated service failure, approve a proposed repair, and verify recovery before closing the incident. `Python` `FastAPI` `MCP` `SQLite`
- **[CropHealthAI](https://github.com/Harshit1676/CropHealthAI)** · Classifies crop diseases and pests from images. The Streamlit interface lets you inspect a prediction one image at a time. `TensorFlow` `EfficientNetB0` `Streamlit`
- **[ML Playground](https://github.com/Harshit1676/ml-playground)** · An interactive tool for learning how models train. Change a linear regression setting and compare the loss curves. `React` `TypeScript` `FastAPI`

## Tools I use

**Languages:** Python, C++, TypeScript, SQL  
**Apps and data:** FastAPI, React, Next.js, PostgreSQL, SQLite, Docker  
**Machine learning:** PyTorch, TensorFlow, scikit-learn, OpenCV

I’m interested in software engineering and applied AI internships. [Connect on LinkedIn](https://www.linkedin.com/in/harshitpandey1676/) or [browse my repositories](https://github.com/Harshit1676?tab=repositories).
