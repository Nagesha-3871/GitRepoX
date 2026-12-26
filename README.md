# 🚀 GitRepox

**A Universal GitHub Repository Visualizer by Nagesha G**

GitRepox is a lightweight, open-source tool designed to transform public GitHub repositories into unique, animated 2D visuals. Whether you are showcasing your portfolio on LinkedIn or analyzing project metrics, GitRepox generates high-quality GIFs that highlight repository stats and content in a "Data Galaxy" format.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)] 
## ✨ Features

*   **🌌 Data Galaxy Visualization:** Converts README keywords into a rotating, animated galaxy of data points.
*   **📊 Dynamic Stats Cards:** Generates clean, dark-mode cards showing Stars, Forks, and Primary Language.
*   **🔒 Privacy-First:** Works entirely with the public GitHub API; no user data is stored.
*   **🎨 Unique Design:** Uses a custom "Cyberpunk" color palette (`#0f172a` & `#38bdf8`) for a modern look.
*   **⬇️ One-Click Download:** Export your unique visuals as high-quality GIFs for social media.

## 🛠️ Tech Stack

*   **Frontend:** Streamlit
*   **Backend:** Python, PyGithub
*   **Visualization:** Matplotlib, NumPy, ImageIO
*   **Deployment:** Streamlit Community Cloud

## 🚀 Getting Started

### Prerequisites
*   Python 3.8+
*   pip

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/Nagesha-3871/gitrepox.git
    cd gitrepox
    ```

2.  Create a virtual environment and activate it:
    ```cmd
    python -m venv .venv
    .venv\Scripts\activate  # For Windows
    ```

3.  Install the required dependencies:
    ```bash
    pip install streamlit PyGithub Pillow matplotlib imageio numpy
    ```

### Running the App

Start the local server:
```bash
streamlit run app.py
```
Open your browser and navigate to `http://localhost:8501`.

## 💡 How It Works

1.  **Input:** The user provides a public GitHub username and repository name.
2.  **Fetch:** The app uses the `PyGithub` library to retrieve repository metadata and the raw README text.
3.  **Process:** 
    *   For **Stats Cards**, it extracts stars, forks, and language.
    *   For **Data Galaxy**, it performs keyword frequency analysis on the README.
4.  **Render:** Using `matplotlib`, it generates 20 frames of animation where borders pulse or keywords rotate.
5.  **Export:** `imageio` compiles these frames into a seamless, loopable GIF.

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

## 👤 Author

**Nagesha G**
*   [GitHub](https://github.com/Nagesha-3871)
*   [LinkedIn](https://www.linkedin.com/in/nagesha-g/)

---
*Built with ❤️ using Streamlit and Python.*
