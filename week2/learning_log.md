## Week 2, Day 1: LLM fundamentals and first calls

- **Built:**
  - created a `.env` file and used pythons dotenv method to load the api key and used the client to list the google AI models having "flash" and "pro" in their names.
  - Used google genai SDK and made an API call by giving "gemini-3.5-flash" a prompt and studied the response.
  - Used httpx to prompt Ollama with gemma3:1b running locally and studied the response. 

- **Broke:**
  - When using payload with "stream": True, the response.json() receives several object which JSON parser fails to parse, Because Ollama sends one JSON object per line as part of the response. Streaming is used for this later.

- **Learned:**
  - The API key lives in .env file s it should not be committed as well as used directly in the code. Java comparison: environment variables and System.getenv.
  - types.GenerateContentConfig holds the additional settings/rule for one request to be followed by the AI. Its similar to how Java uses Options ie. optional config parameter defined using GenerateContentConfig in java.
  - httpx.post(..., json=payload) sends the request as JSON, like RestTemplate.postForObject in java.
  - Thinking level decides how much a model is Tasked with Thinking. "High" thinking level means higher token usage as well as time taken for response. "Low" means low thinking so low token usage. Thinking tokens are hidden but are counted with every API call. If want to minimize token usage, use thinking level = `minimal` which used 0 tokens.
  - Calling local AI is just like calling an `endpoint` by using httpx and providing the right url. Use: `http://localhost:11434/` to check if Ollama is running locally.
  - To count the total tokens per second use formula : `eval_count / eval_duration * 1_000_000_000`. 
  - The response 'field name' differ while using the different models (local/Using API). For example - prompt_eval_count while using gemma3:1b(local) is equivalent to prompt_token_count while using "gemini-3.5-flash" and eval_count in gemma3:1b is equivalent to  candidates_token_count while using "gemini-3.5-flash".
  - The Gemini 3 docs suggest to not use temperature with any specific value but to use with its default value(applies automatically when not using in the config).
  - To use the correct AI model use client.models.list() instead of copying model names from docs. Use-full when you are not sure which model can be used with your account or region and to avoid typos.
- **Next:** Day 2 - Prompt engineering, roles, delimiters, versioned templates,
Test using 3 prompt variants and record which works best.