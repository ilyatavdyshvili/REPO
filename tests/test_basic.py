from src.models.detector import analyze_image
import tempfile
from PIL import Image

def test_analyze_image():
    # создаём тестовое изображение
    with tempfile.NamedTemporaryFile(suffix=".jpg") as tmp:
        img = Image.new("RGB", (100, 100))
        img.save(tmp.name)

        result = analyze_image(tmp.name)

        assert "probability" in result
        assert "class" in result
