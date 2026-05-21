# Urban Environment Simulation for Automated Walkability Assessment

## Overview
This project focuses on the automated generation of urban street-view images for walkability analysis.

Using CARLA Simulator, a vehicle equipped with a camera navigates dynamically generated routes and captures images under controlled traffic conditions. 

The collected data is processed through a data augmentation pipeline to increase dataset size and variability.

The goal is to efficiently generate structured datasets for computer vision tasks, reducing the need for manual data collection.

---

## My Contribution
- Designed and implemented the full simulation pipeline in Python
- Managed vehicle behavior and camera configuration
- Developed dynamic route generation logic
- Implemented traffic generation and control using CARLA Traffic Manager
- Developed image acquisition workflow  
- Built data augmentation pipeline with structured output

---

## Key Features
- Automated image acquisition through simulation  
- Dynamic route generation with randomized waypoints 
- Traffic scenario generation at each acquisition point  
- Controlled simulation using CARLA Traffic Manager  
- Structured dataset generation  
- Data augmentation pipeline with multiple transformations    

---

## How It Works
1. A vehicle is spawned inside the CARLA environment  
2. A dynamic path is generated using random waypoint distances 
3. The vehicle navigates autonomously along the route  
4. At each waypoint:
   - the vehicle stops  
   - traffic is generated dynamically  
   - an image is captured through controlled sensor activation
5. Images are stored automatically  
6. Traffic is removed and the vehicle continues
7. A data augmentation pipeline generates additional samples  

---

## Simulation Output

Example images generated from the simulation:

![Simulation Output](assets/immaginiSimulazione.png)

---

## Data Augmentation

The augmentation pipeline applies multiple transformations:

- Flip  
- Rotation  
- Contrast adjustment  
- Brightness variation  
- Scaling  
- Perspective transformation  
- Translation  
- Shearing  
- Combined transformations (mix)

The output dataset preserves the input structure and organizes images by transformation type.

---

## Augmentation Results

Examples of augmented images (Waypoint B):

![Simulation Output](assets/immaginiDataAugmentation1.png)

---

## Repository Structure

```text
walkability-dataset-generation-carla
│
├── assets/
├── augmentation/
│   ├── input/
│   └── data_augmentation.py
├── carla/
│   └── carla_simulation.py
├── thesis/
│   └── thesis.pdf
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Requirements

The project requires a working CARLA Simulator environment.

---

## Running

Start the CARLA simulator environment, then run:

```bash
python carla/carla_simulation.py
```

To execute the augmentation pipeline:

```bash
python augmentation/data_augmentation.py
```

An example input image is already included inside:

```text
augmentation/input/
```

Generated outputs are created automatically during execution.

---

## Tech Stack
- Python  
- CARLA Simulator  
- ImgAug  
- NumPy  
- OpenCV

---

## Project Scope
This project focuses on data generation, not AI model training.

It demonstrates how simulation can be used to efficiently produce diverse datasets for computer vision tasks.

---

## Author
Bachelor Thesis Project – Computer Science  
University of Cagliari