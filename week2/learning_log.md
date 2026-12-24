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

## Week 2, Day 2: Prompt engineering, roles, delimiters, versioned templates, Test using 3 prompt variants and record which works best

- **Built:**
  - User generated Tickets/queries - TICKETS, HOLDOUT_TICKETS, FRESH_TICKETS
  - Prompts to identify the type and priority of tickets/queries.
  - Score scripts to read tickets and generate score based on prompts versions.

- **Broke:**
  - Changing one rule for priority or for category changes the category or priority score - 
    - After adding "renewal of service" to the account category, results in ticket 3's priority changed and changed ticket 5's category, changing the score. The reason is that - a small model reads the whole prompt together, because small models struggles with reasoning when multiple lines of prompts are involved. So small models try to join information together and So one line of prompt can affect other fields.

- **Learned:**
  - While making changes to the prompt versions, always make one change at a time and keep testing each change against the rule and definition defined for the model.
  - Just like Java and Functional tests how you write one line of code/Test and checks whether it is breaking other codes/Tests logic or not.
  - Change prompt variants by adding variations of new versions, don't modify existing prompt versions. This way it will be easy to compare output/score. And change one thing at a time and test, then something else and test. Not everything at once.
  - If changing models, Test all prompt variation on that single model. Do Not mix models by running one prompt variation with one model and second prompt variation with another model.
  
- **Score:**
  - `V4b` Scored Highest: 11/16 in Category test and 14/16 in Priority Test and achieved top score only by a margin of 1 point for category test using V6 (10/16) and by 2 points for priority test using V4 (12/16).
- **Next:** Day3 - Structured output - Ask the model for JSON that matches a Pydantic schema, Validate the response, and retry with the error message when validation fails. Practice on three tasks: classification, field extraction, and summarization with a fixed format. Test V4b Using Gemini API Key to test the score.
