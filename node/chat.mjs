import OpenAI from "openai";

const apiKey = process.env.WOOFAPI_API_KEY;
const model = process.env.WOOFAPI_MODEL;
const baseURL = process.env.WOOFAPI_BASE_URL ?? "https://api.woofapi.com/v1";

if (!apiKey) {
  throw new Error("Set WOOFAPI_API_KEY before running this example.");
}
if (!model) {
  throw new Error("Set WOOFAPI_MODEL to a model available in your account.");
}

const client = new OpenAI({ apiKey, baseURL });
const response = await client.chat.completions.create({
  model,
  messages: [{ role: "user", content: "Reply with: WoofAPI connection OK" }],
});

console.log(response.choices[0].message.content);

