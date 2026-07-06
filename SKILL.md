---
name: chibi-sticker-generator
description: Generate cute 3D anthropomorphic chibi mascot sticker icons using the Hebine API.
---

# Chibi Sticker Generator

Use this skill to generate consistent, adorable 3D chibi mascot stickers (表情包图标) using the OpenAI API (or compatible APIs like Hebine). The prompts are optimized to produce a "plush toy texture, kawaii style, transparent background sticker" look.

## Configuration

Before using the script, configure your API key as an environment variable to avoid hardcoding secrets. You can also customize the API endpoint if needed.

```bash
export OPENAI_API_KEY="your_api_key_here"
# Optional: Override the default API URL (defaults to https://api.openai.com/v1)
export OPENAI_BASE_URL="https://api.openai.com/v1"
```

If you are using the Hebine API, set them like this:
```bash
export OPENAI_API_KEY="your_hebine_key"
export OPENAI_BASE_URL="https://ai.hebine.com/v1"
```

## Usage

Use the provided Python script `scripts/generate_chibi.py` to call the API and download the image.

```bash
# Basic usage (defaults to blue whale with a pink blush)
python3 scripts/generate_chibi.py --output blue_whale.png

# Generate a different animal (e.g., a cat)
python3 scripts/generate_chibi.py --animal "cat" --features "orange tabby fur, little paws, white belly" --expression "happy smile" --output happy_cat.png

# Generate different expressions for the same animal
python3 scripts/generate_chibi.py --animal "blue whale" --features "tiny fins, blue and light blue gradient skin, white belly" --expression "crying with big tears" --output crying_whale.png

# Advanced usage (override built-in template with a full prompt string)
python3 scripts/generate_chibi.py --output custom.png --raw-prompt "cute 3D anthropomorphic chibi Shiba Inu mascot sticker, [details...]   [negative keywords...]"
```

## Options

- `--animal`: The animal for the mascot (default: `blue whale`)
- `--features`: The physical features of the animal (default: `tiny fins, blue and light blue gradient skin, white belly`)
- `--expression`: The facial expression or emotion (default: `pink blush`)
- `--output`: The path to save the generated image (default: `output.png`)
- `--model`: The model to use (default: `dall-e-3`, for Hebine use `gpt-image-2`)
- `--raw-prompt`: Completely overrides the built-in template with this exact string. Useful for advanced prompts that include specific accessories or negative prompts (separated by spaces at the end).
