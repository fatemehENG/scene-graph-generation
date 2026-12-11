# Scene Graph Generation from Images

A Python project that detects objects in images, extracts their spatial relationships, and represents them as a **Scene Graph** using YOLOv8 and NetworkX.

## Features

- Object detection using pretrained YOLOv8n.
- Spatial relationship extraction:
  - `left_of`, `right_of`
  - `above`, `below`
  - `near`, `overlapping`
- Scene graph construction and visualization.
- Spatial queries with inverse directional relationship support.
- Export results to JSON files.

## Project Structure

```text
scene_graph/
├── data/
│   └── images/
├── outputs/
│   ├── scene_graph.png
│   ├── results.json
│   └── query_results.json
├── src/
│   ├── detection.py
│   ├── relationships.py
│   ├── graph_builder.py
│   ├── visualization.py
│   ├── graph_queries.py
│   └── save_results.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies

- Python
- PyTorch
- YOLOv8 (Ultralytics)
- NetworkX
- Matplotlib
- NumPy

## Installation

Clone the repository:

```bash
git clone https://github.com/fatamahENG/scene-graph-generation.git
cd scene-graph-generation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Place an image in the `data/images/` directory.
2. Set the image path in `main.py`:

```python
image_path = "data/images/img2.jpg"
```

3. Run the project:

```bash
python main.py
```

YOLOv8n weights will be downloaded automatically if they are not already available.

## Example Query

Find objects located to the right of a cup:

```python
query_results = find_object(scene_graph, "cup", "right_of")
```

## Output

The generated files are saved in the `outputs/` directory:

- `scene_graph.png` – Scene graph visualization.
- `results.json` – Detected objects and spatial relationships.
- `query_results.json` – Spatial query results.

### Example Visualization

![Scene Graph Example](outputs/scene_graph.png)

---

*Developed for educational purposes.*