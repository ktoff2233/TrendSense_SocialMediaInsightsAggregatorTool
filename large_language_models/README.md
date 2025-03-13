# AI Model for Content Analysis

## Overview
This AI-powered model analyses media content and evaluates its impact on businesses and marketing strategies. The model categorizes content, evaluates risks and opportunities, and ensures compliance with safety guidelines.

## Installation
Ensure you have Python installed, then install the required dependencies:

```sh
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Gemini API key:

```
GEMINI_API_KEY=your_api_key_here
```
# AI Model Configuration

### `default_model_max_tokens = 2000`
- **Description**: Sets the maximum number of tokens the model can process in a single response.
- **Purpose**: Controls the length of the output text.
- **Default**: 2000 tokens.

### `default_model_temperature = 0.5`
- **Description**: Controls the randomness and creativity of the model's responses.
- **Purpose**: Lower values make the output more deterministic, higher values make it more creative.
- **Default**: 0.5.

### `default_top_p = 0.95`
- **Description**: Controls the cumulative probability distribution for token selection (nucleus sampling).
- **Purpose**: Limits token choices to the top 95% most probable tokens.
- **Default**: 0.95.

### `default_top_k = 64`
- **Description**: Limits the model to choosing from the top `k` most probable tokens.
- **Purpose**: Controls the diversity of the generated output.
- **Default**: 64.

## Usage

### Initializing the Model
```python
from large_language_models.text_analysis import AIModel

model = AIModel()
```

### Modifying Parameters
```python
temperature = 0.3
p = 0.5
k = 44
model = AIModel( temperature = temperature, top_p = p, top_k = k)
```


### Generating Content Analysis
```python
prompt = "Analyze this content: Super Bowl Halftime Show."
response = model.generate_content_analysis(prompt)
print(response)
```

### Processing Media Files
#### Image Processing:
```python
image_url = "https://example.com/image.jpg"
response = model.generate_content_analysis("Analyze this image", image_url)
print(response)
```

#### Video Processing:
```python
video_url = "https://example.com/video.mp4"
response = model.generate_content_analysis("Analyze this video", video_url)
print(response)
```

### Content Categorization
```python
prompt = "Categorize this: 'Drake's new album'."
response = model.generate_content_analysis(prompt)
print(response)
```

## Features
- Supports text, image, and video analysis
- Identifies business opportunities and risks
- Provides safety category violations
- Logs analysis outputs

## Logging
To enable logging, pass `log=True` when calling `generate_content_analysis`:
```python
response = model.generate_content_analysis("Analyze content", log=True)
```
Logs are stored in the `output/` directory with timestamps.


# Testing Media with AI Models


---

## Using Media

### Model Setup
```python
model = AIModel()
```

### Images with URL
```python
import requests
from some_module import types

imageURL = "https://t3.ftcdn.net/jpg/02/36/99/22/360_F_236992283_sNOxCVQeFLd5pdqaKGh8DRGMZy7P4XKm.jpg"
image = types.Part.from_bytes(data=requests.get(imageURL).content, mime_type="image/jpeg")
model.generate_content_analysis("What is the content of this image?", image, True)
```

### Images with Path
```python
import pathlib

image_path = "path/to/image.*"
image = types.Part.from_bytes(data=pathlib.Path(image_path).read_bytes(), mime_type="image/*")
model.generate_content_analysis("What is the content of this image?", image, True)

# Alternative approach
file_ref = model.client.files.upload(file=image_path)  # Up to 20GB for project, 2GB max single file, stored for 48h
model.generate_content_analysis("What is the content of this image?", file_ref, True)

# Remove image (not necessary due to 48h auto-deletion)
model.client.files.delete(file_ref.name)
```

### Videos
```python
import time

# Upload video
print("Uploading file...")
video_path = "path/to/video.mp4"
video_file = model.client.files.upload(file=video_path)  # Up to 20GB for project, 2GB max single file, stored for 48h
print(f"Completed upload: {video_file.uri}")

# Wait for video to be available
while video_file.state.name == "PROCESSING":
    print('.', end='')
    time.sleep(1)
    video_file = model.client.files.get(name=video_file.name)
    
if video_file.state.name == "FAILED":
    raise ValueError(video_file.state.name)

model.generate_content_analysis("What is the content of the video?", video_file, True)

# Remove video (not necessary due to 48h auto-deletion)
model.client.files.delete(name=video_file.name)
```

