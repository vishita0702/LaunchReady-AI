import os
from dotenv import load_dotenv
import google.generativeai as genai

from prompts.prompt import SYSTEM_PROMPT

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")


# ===========================
# Launch Plan Generator
# ===========================

def generate_launch_plan(business_idea, category):

    prompt = f"""
{SYSTEM_PROMPT}

Business Idea:
{business_idea}

Business Category:
{category}

Generate a professional launch plan.
"""

    response = model.generate_content(prompt)

    return response.text


# ===========================
# Brand Identity Generator
# ===========================

def generate_brand_identity(business_idea):

    prompt = f"""
You are an expert branding consultant.

Business Idea:
{business_idea}

Generate the following:

# 💡 Business Names
Suggest exactly 5 unique, premium and memorable business names.

# 📱 Instagram Username Ideas
Suggest exactly 5 Instagram usernames.

# 🌐 Domain Name Ideas
Suggest exactly 5 domain name ideas.

Do NOT mention whether they are available.

# 📝 Taglines
Suggest exactly 5 short and catchy taglines.

Rules:
- Return everything in Markdown.
- Keep it clean and professional.
- Do not explain anything.
"""

    response = model.generate_content(prompt)

    return response.text