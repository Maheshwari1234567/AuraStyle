from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from database import collection

import torch
import clip
from PIL import Image
import io

import products

app = FastAPI()

# Serve static files (CSS & JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load CLIP model
device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

# Home page
@app.get("/")
async def home():
    return FileResponse("index.html")

# Match endpoint
@app.post("/match")
async def match_style(
    text: str = Form(...),
    file: UploadFile = File(...)
):
    try:
        image_bytes = await file.read()

        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        image = preprocess(image).unsqueeze(0).to(device)

        text_tokens = clip.tokenize([text]).to(device)

        with torch.no_grad():
            image_features = model.encode_image(image)
            text_features = model.encode_text(text_tokens)

            similarity = torch.cosine_similarity(
                image_features,
                text_features
            ).item()

        return {
            "score": round(similarity * 100, 2)
        }

    except Exception as e:
        return {
            "error": str(e)
        }
@app.get("/products")
async def get_products():

    products = list(collection.find({}, {"_id": 0}))

    return products