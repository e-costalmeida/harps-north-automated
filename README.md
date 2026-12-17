<div align="center">

# 🔭 HARPS-North Data Downloader

### Automating the search and retrieval of stellar spectra from the HARPS-North archive.

<img src="https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExb2FoOW05dWc1c2duZmJxeWtudDd3aDJleHRxdWUzNnF3ZTVjcTd3MCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/26gskf95cHOTlQOL6/giphy.gif" width="280" alt="Astronomer observing the stars">

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Automation](https://img.shields.io/badge/Automation-Web%20Scraping-blueviolet?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 🌌 Overview

**HARPS-North Data Downloader** is a Python script designed to automate the search and download of stellar observational data from the [HARPS-North archive](https://archives.ia2.inaf.it/tng/).

The script uses Selenium to interact with the web interface to retrieve available data based on a predefined list of stellar identifiers, eliminating the need to manually search for and download individual observations.

This tool was developed to streamline the data acquisition process and facilitate the collection of stellar spectra for astronomical research.

## ✨ Features

- **Automated Search:** Searches the HARPS-North archive using a predefined list of stellar identifiers.
- **Batch Processing:** Processes multiple targets from a single input file.
- **Automatic Downloads:** Retrieves available observational data without requiring manual interaction with the archive.
- **Streamlined Workflow:** Simplifies the initial data acquisition stage of astronomical research.

## 📂 Repository Structure

```text
HARPS-North/
│
├── HARPS-North.py    # Web scraping and automated data download
├── north.txt         # List of stellar identifiers
├── README.md         # Project documentation
└── LICENSE           # MIT License
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/e-costalmeida/HARPS-North.git
```

### 2. Prepare the input file

Create or edit `north.txt` with the identifiers of the stars you want to search for in the HARPS-North archive.

### 3. Run the script

Execute the Python script:

```bash
python HARPS-North.py
```

The script will automatically search the archive for the specified stellar targets and download the corresponding available observational data.

## 🔬 Scientific Context

The **HARPS-North** (High Accuracy Radial velocity Planet Searcher for the Northern hemisphere) instrument is an astronomical spectrograph used for high-precision stellar radial velocity measurements.

Access to its observational data is valuable for several areas of astrophysical research, including:

- Stellar characterization.
- Radial velocity studies.
- Exoplanet detection and characterization.
- Spectroscopic analysis.

Automating data retrieval helps reduce repetitive tasks and makes the preparation of large observational datasets more efficient.

## 🛠️ Technologies

- **Python** — scripting and automation.
- **Web Scraping** — automated interaction with the HARPS-North archive.
- **Batch Data Processing** — retrieval of observational data from multiple stellar targets.

## 📚 Citation

If you use this code in your research, scientific work, or publications, please cite the associated research article:

**[Read the research article — The Astronomical Journal (2026)](https://scixplorer.org/abs/2026AJ....172...96C/abstract)**

Giving appropriate credit helps acknowledge the scientific work associated with this software.

## 📜 License

This project is distributed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

### ✨ Exploring the stars, one spectrum at a time. ✨

Made with curiosity and Python. 🪐

**[GitHub Profile](https://github.com/e-costalmeida)**

</div>
