# Font Recognition System

## Tech Stack

- Python
- TensorFlow/Keras
- PIL
- OpenCV
- FastAPI
- React + Vite

## Folder Structure

```text
font-recognition-system/
├── backend/
│   ├── main.py
│   ├── predict.py
│   └── requirements.txt
├── dataset/
│   ├── train/
│   └── test/
├── frontend/
│   ├── index.html
│   ├── package.json
│   └── src/
│       ├── App.jsx
│       └── main.jsx
├── generate_font_dataset.py
├── train_model.py
└── README.md
```

## Dataset Setup

Generate a sample dataset using:

```powershell
python generate_font_dataset.py
```

This creates font image folders inside:
- `dataset/train`
- `dataset/test`

## How To Train Model

```powershell
python train_model.py
```

This saves the trained model as `font_model.h5`.

## How To Run Backend

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## How To Run Frontend

```powershell
cd frontend
npm install
npm run dev
```

## Example Input/Output

### Input
- Uploaded text image generated in `Arial`

### Output
- Predicted font: `Arial`
- Confidence: `92.4`

## Future Improvements

- Add more font classes
- Improve robustness for low-quality images
- Support real scanned documents
- Store prediction history