# Harshit Pandey

**B.Tech Computer Science & Engineering at Lovely Professional University**

I build software that makes machine learning usable, from webcam-based coaching to visual tools for learning how models work. I’m looking for software engineering and AI/ML internships.

**[Try CropHealthAI](https://crophealthai-app.streamlit.app/Disease_Detection) · [Explore projects](#explore-projects) · [LinkedIn](https://www.linkedin.com/in/harshitpandey1676/)**

## Explore projects

Expand a project to see how it works, then jump into the demo, setup guide, or source.

<details open>
<summary><strong>CropHealthAI</strong> · Computer vision you can try</summary>

Upload a crop image in the Streamlit app to see the model’s predicted class. I fine-tuned EfficientNetB0 on 22 crop pest and disease classes and measured **70.3% validation accuracy**.

**[Open the app](https://crophealthai-app.streamlit.app/Disease_Detection)** · [View source](https://github.com/Harshit1676/CropHealthAI)

</details>

<details>
<summary><strong>Biomechanics Coach</strong> · From webcam frames to movement feedback</summary>

The local app uses MediaPipe landmarks and configurable rules to give feedback on exercises such as squats, deadlifts, and planks. FastAPI sends live results to the Streamlit interface over a WebSocket.

```mermaid
flowchart TD
    camera["Webcam frame"] --> pose["MediaPipe landmarks"]
    pose --> rules["Joint angles and YAML rules"]
    rules --> feedback["Feedback and rep tracking"]
    feedback --> ui["Streamlit via WebSocket"]
```

[Run locally](https://github.com/Harshit1676/-biomechanics-coach#installation) · [Browse the exercise rules](https://github.com/Harshit1676/-biomechanics-coach/tree/main/rules)

</details>

<details>
<summary><strong>ML Playground</strong> · Change the settings and see what the model learns</summary>

I’m building an interactive learning app where you can change a dataset or training parameter and inspect the effect on a model. React displays the controls and plots. FastAPI serves a separate Python ML engine.

**Try it locally.** Load the same linear regression dataset twice using a fixed seed. Change only the learning rate, then compare the loss curves.

[Run the playground locally](https://github.com/Harshit1676/ml-playground#local-development-windows-powershell) · [Read the architecture](https://github.com/Harshit1676/ml-playground/blob/main/docs/ARCHITECTURE.md)

</details>

<details>
<summary><strong>Priority Task Scheduler</strong> · A C++ scheduling simulation</summary>

Inspect how a min-heap picks the next task and how aging raises the effective priority of waiting tasks. Try changing the aging window in the sample input and compare execution order and wait times.

[Open the sample input](https://github.com/Harshit1676/DSA_TASK_SCHEDULER/blob/main/sample_input.txt) · [Build and run the simulator](https://github.com/Harshit1676/DSA_TASK_SCHEDULER#build-instructions)

</details>

## What I work with

**Software** · Python, C++, FastAPI, React, TypeScript  
**Machine learning** · NumPy, scikit-learn, TensorFlow, OpenCV, MediaPipe

[Browse my GitHub activity](https://github.com/Harshit1676?tab=overview#contribution-graph) · [Connect on LinkedIn](https://www.linkedin.com/in/harshitpandey1676/)
