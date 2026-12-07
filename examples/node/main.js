import OpenAI from "openai";
import "dotenv/config";

const client = new OpenAI({
  apiKey: process.env.API_KEY,
  baseURL: process.env.API_BASE_URL || "https://api.openai.com/v1",
});

// Change this one string to switch models. Names depend on your provider.
const MODEL = process.env.MODEL || "gpt-5";

const response = await client.chat.completions.create({
  model: MODEL,
  messages: [
    {
      role: "user",
      content:
        "Review this idea in 3 bullet points: using one API key to switch between LLMs by task.",
    },
  ],
});

console.log(response.choices[0].message.content);
