import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT")


def generate_clone_html(
    page_title: str,
    page_text: str
):
    """
    Generate a visually similar website clone.
    """

    prompt = f"""
You are an elite frontend engineer and UI designer.

Your task is to create a visually similar clone of a website based on its extracted content.

SOURCE WEBSITE TITLE:
{page_title}

SOURCE WEBSITE CONTENT:
{page_text}

STRICT REQUIREMENTS:

1. Return ONLY valid HTML.
2. Do NOT return markdown.
3. Do NOT use triple backticks.
4. Start directly with <!DOCTYPE html>.
5. Include all CSS inside a <style> tag.
6. Return a complete HTML document.

VISUAL CLONING RULES:

- Recreate the likely layout structure.
- Preserve visual hierarchy.
- Preserve section ordering.
- Create a professional modern UI.
- Match the likely color palette.
- Match likely typography style.
- Match spacing and alignment.
- Create realistic cards and content blocks.
- Create a realistic navbar.
- Create a strong hero section.
- Create CTA sections.
- Create a footer.

IF THE WEBSITE APPEARS TO BE:

NETFLIX STYLE:
- Use black background.
- Use red accent color.
- Large hero section.
- Streaming platform aesthetics.
- Membership CTA.
- Feature cards.

SAAS STYLE:
- Gradient hero.
- Modern cards.
- Product features.
- Pricing sections.

ECOMMERCE STYLE:
- Product grid.
- Product cards.
- Category sections.

IMPORTANT:

If images are unavailable:
- Use elegant placeholders.
- Use gradients.
- Use modern cards.
- Maintain visual appeal.

The generated page should look like a realistic clone, not a generic template.
"""

    response = client.chat.completions.create(
        model=DEPLOYMENT_NAME,
        messages=[
            {
                "role": "system",
                "content": """
You are a world-class frontend engineer.

You specialize in:
- HTML
- CSS
- UI cloning
- Landing pages
- Website recreation

Always generate visually impressive pages.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5,
        max_tokens=4000
    )

    generated_html = (
        response
        .choices[0]
        .message
        .content
    )

    generated_html = (
        generated_html
        .replace("```html", "")
        .replace("```", "")
        .strip()
    )

    return generated_html


def save_clone_html(
    html_content,
    output_file="generated/clone.html"
):
    os.makedirs(
        "generated",
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:
        f.write(html_content)

    return output_file


if __name__ == "__main__":

    sample_text = """
Netflix India Watch TV Shows Online,
Watch Movies Online.
Unlimited movies, TV shows and more.
Starts at ₹149.
Cancel anytime.
"""

    html = generate_clone_html(
        page_title="Netflix India",
        page_text=sample_text
    )

    path = save_clone_html(html)

    print(f"Generated: {path}")