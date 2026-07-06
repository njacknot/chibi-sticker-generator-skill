# Chibi Mascot Sticker Generator

A Python script to generate adorable 3D anthropomorphic chibi mascot stickers using the OpenAI API (or compatible APIs like Hebine). The prompts are carefully tuned to produce a "plush toy texture, kawaii style, transparent background sticker" aesthetic, perfect for custom emojis and icons.

## Examples: Shiba Inu

Here are some examples of Shiba Inu stickers generated with this tool:

| Example 1 | Example 2 |
| :---: | :---: |
| <img src="assets/1.png" width="300" /> | <img src="assets/2.png" width="300" /> |

| Example 3 | Example 4 |
| :---: | :---: |
| <img src="assets/3.png" width="300" /> | <img src="assets/4.png" width="300" /> |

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

Use the provided Python script `scripts/generate_chibi.py` to call the API and download the image directly.

```bash
# Basic usage (defaults to blue whale)
python3 scripts/generate_chibi.py --output mascot.png

# Generate a Shiba Inu (like the examples above)
python3 scripts/generate_chibi.py \
  --animal "Shiba Inu dog" \
  --features "orange and white fur, curly tail, perky ears" \
  --expression "happy smile" \
  --output shiba_smile.png

# Generate a different expression
python3 scripts/generate_chibi.py \
  --animal "Shiba Inu dog" \
  --features "orange and white fur, curly tail, perky ears" \
  --expression "angry face with steam" \
  --output shiba_angry.png
```

## Command Line Options

- `--animal`: The animal for the mascot (default: `blue whale`)
- `--features`: The physical features of the animal (default: `tiny fins, blue and light blue gradient skin, white belly`)
- `--expression`: The facial expression or emotion (default: `pink blush`)
- `--output`: The path to save the generated image (default: `output.png`)
- `--model`: The model to use (default: `dall-e-3`, for Hebine use `gpt-image-2`)

## Expressions Cheat Sheet

Not sure what to use for the `--expression` parameter? Here are some highly effective prompt combinations for generating sticker-style expressions and gestures:

### 🌟 Happy & Positive (开心 / 正面)
- `"happy smile, pink blush, waving hand cheerfully"` (开心笑，粉红脸颊，高兴地挥手)
- `"laughing out loud, eyes closed, hands holding belly"` (大笑，闭眼，手捧肚子)
- `"eyes shining with stars, mouth wide open in awe, hands on cheeks"` (星星眼，惊讶地张大嘴巴，双手托腮)
- `"giving a thumbs up, confident wink, cool smile"` (竖起大拇指，自信的Wink，酷酷的笑)

### 😭 Sad & Negative (悲伤 / 负面)
- `"crying with big anime tears, sad puppy eyes, drooping arms"` (流着夸张的动漫眼泪，可怜巴巴的眼神，手臂下垂)
- `"sulking, puffed up cheeks, looking away, arms crossed"` (生闷气，鼓起腮帮子，看向别处，双手交叉)
- `"shocked, pale face, jaw dropped, hands on head"` (震惊，脸发白，下巴掉下，双手抱头)

### 😡 Angry & Dramatic (愤怒 / 夸张)
- `"angry face with steam blowing out of ears, furrowed eyebrows, clenched fists"` (生气的脸，耳朵冒气，皱眉，握紧拳头)
- `"screaming in frustration, sharp teeth showing, flailing arms"` (抓狂尖叫，露出尖牙，挥舞手臂)
- `"determined battle face, squinting eyes, pointing forward"` (坚定的表情，眯眼，向前指)

### 🤪 Cute & Quirky (可爱 / 搞怪)
- `"sticking tongue out playfully, winking one eye, doing a peace sign"` (调皮地吐舌头，单眼wink，比V字手势)
- `"sleeping peacefully, snot bubble from nose, hugging a tiny pillow"` (安详地睡觉，鼻子里冒出鼻涕泡，抱着小枕头)
- `"confused, head tilted to the side, scratching head"` (疑惑，歪头，抓脑袋)
- `"cheeks stuffed with food, happy munching, holding a snack"` (两颊塞满食物，开心地咀嚼，手里拿着零食)

## Advanced Full Prompts (With Negative Prompts)

For the absolute best results (including accessories, specific poses, and negative prompts), you can completely override the script's built-in template by using the `--raw-prompt` argument. 

Here are some highly detailed advanced templates. Just copy the whole block and pass it to `--raw-prompt "..."`.

### 1. 💻 Exhausted / Working (疲惫打工)
> cute 3D anthropomorphic chibi Shiba Inu mascot sticker, rounded chubby body, oversized head, tiny paws, classic Shiba Inu features, warm orange-brown and cream fur, white belly and muzzle, dark circles under big glossy eyes, soft plush toy texture, adorable kawaii style, consistent mascot design, exaggerated exhausted facial expression, drooping ears, sighing with a sad little mouth, slumped shoulders, typing on a tiny cute laptop, curled fluffy tail drooping down, wearing black thick-rimmed glasses, single character centered, transparent background, sticker style, thick white sticker outline, clean composition, not realistic, no outdoor background, no extra objects   realistic dog, photo-realistic, scary, aggressive, messy background, multiple characters, text, logo, watermark, low quality, distorted face, extra limbs, human hands, background scene

### 2. 🎉 Celebrating / Cheering (开心庆祝 / 加油)
> cute 3D anthropomorphic chibi Shiba Inu mascot sticker, rounded chubby body, oversized head, tiny paws, classic Shiba Inu features, warm orange-brown and cream fur, white belly and muzzle, big expressive glossy eyes, pink blush, soft plush toy texture, adorable kawaii style, consistent mascot design, exaggerated excited facial expression, mouth wide open cheering, jumping up with both paws raised high in the air, curled fluffy tail wagging actively, wearing a red sports headband, floating yellow stars around the character, single character centered, transparent background, sticker style, thick white sticker outline, clean composition, not realistic, no outdoor background, no extra objects   realistic dog, photo-realistic, scary, aggressive, messy background, multiple characters, text, logo, watermark, low quality, distorted face, extra limbs, human hands, background scene

### 3. 🍪 Snacking / Greedy (贪吃 / 护食)
> cute 3D anthropomorphic chibi Shiba Inu mascot sticker, rounded chubby body, oversized head, tiny paws, classic Shiba Inu features, warm orange-brown and cream fur, white belly and muzzle, big expressive glossy eyes, pink blush, soft plush toy texture, adorable kawaii style, consistent mascot design, exaggerated content facial expression, bulging chubby cheeks stuffed with food, chewing happily, holding a giant cartoonish chocolate chip cookie with both paws, curled fluffy tail, wearing a tiny yellow baby bib, single character centered, transparent background, sticker style, thick white sticker outline, clean composition, not realistic, no outdoor background, no extra objects   realistic dog, photo-realistic, scary, aggressive, messy background, multiple characters, text, logo, watermark, low quality, distorted face, extra limbs, human hands, background scene

### 4. ❓ Confused / Questioning (疑惑 / 歪头杀)
> cute 3D anthropomorphic chibi Shiba Inu mascot sticker, rounded chubby body, oversized head, tiny paws, classic Shiba Inu features, warm orange-brown and cream fur, white belly and muzzle, big expressive glossy eyes, pink blush, soft plush toy texture, adorable kawaii style, consistent mascot design, exaggerated confused facial expression, blinking with a slight frown, head tilted 45 degrees to the side, one ear perked up and one ear flopped down, scratching head with one paw, a glowing 3D yellow question mark floating above the head, curled fluffy tail, single character centered, transparent background, sticker style, thick white sticker outline, clean composition, not realistic, no outdoor background, no extra objects   realistic dog, photo-realistic, scary, aggressive, messy background, multiple characters, text, logo, watermark, low quality, distorted face, extra limbs, human hands, background scene
