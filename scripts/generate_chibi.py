#!/usr/bin/env python3
import os
import argparse
import requests
import json
import sys

def main():
    parser = argparse.ArgumentParser(description="Generate chibi mascot stickers using Hebine API")
    parser.add_argument("--animal", type=str, default="blue whale", help="The animal for the mascot (e.g. cat, dog, blue whale)")
    parser.add_argument("--features", type=str, default="tiny fins, blue and light blue gradient skin, white belly", help="Specific features of the animal")
    parser.add_argument("--expression", type=str, default="pink blush", help="Expression or emotion")
    parser.add_argument("--output", type=str, default="output.png", help="Output file path")
    parser.add_argument("--model", type=str, default="dall-e-3", help="Model to use (default: dall-e-3, for Hebine use gpt-image-2)")
    parser.add_argument("--raw-prompt", type=str, default="", help="If provided, completely overrides the built-in template with this exact string")
    
    args = parser.parse_args()
    
    if args.raw_prompt:
        prompt = args.raw_prompt
    else:
        # Prompt template provided by user
        prompt = f"cute 3D anthropomorphic chibi {args.animal} mascot sticker, rounded chubby body, oversized head, {args.features}, big expressive eyes, {args.expression}, plush toy texture, adorable kawaii style, consistent mascot design, exaggerated facial expression, simple human-like gesture, single character centered, transparent background, sticker style, clean composition, not realistic, no background"
    
    # API configuration via environment variables
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY environment variable is not set.")
        print("Please set it using: export OPENAI_API_KEY='your_api_key'")
        sys.exit(1)
        
    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    url = base_url.rstrip("/")
    if not url.endswith("/images/generations"):
        url += "/images/generations"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    payload = {
        "model": args.model,
        "prompt": prompt,
        "n": 1,
        "size": "1024x1024"
    }
    
    print(f"Generating image for prompt:\n{prompt}\n")
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        
        data_obj = data['data'][0]
        if 'url' in data_obj:
            image_url = data_obj['url']
            print(f"Image generated successfully. Downloading from: {image_url}")
            
            img_response = requests.get(image_url)
            img_response.raise_for_status()
            
            with open(args.output, 'wb') as f:
                f.write(img_response.content)
        elif 'b64_json' in data_obj:
            import base64
            print("Image generated as base64! Saving to file...")
            with open(args.output, "wb") as f:
                f.write(base64.b64decode(data_obj["b64_json"]))
        else:
            raise KeyError("Neither 'url' nor 'b64_json' found in response.")
            
        print(f"Image saved to {args.output}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error generating image: {e}")
        if 'response' in locals() and hasattr(response, 'text'):
            print(f"Response text: {response.text}")
        sys.exit(1)
    except (KeyError, IndexError) as e:
        print(f"Error parsing API response. Unexpected format: {e}")
        if 'data' in locals():
            print(f"Response json: {json.dumps(data, indent=2)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
