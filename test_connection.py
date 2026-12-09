"""Run `python test_connection.py` BEFORE the app to verify IBM watsonx.ai credentials (a past top submission did this too)."""
import config
from llm import GraniteLLM

print("API key set     :", bool(config.WATSONX_API_KEY()))
print("Project ID set  :", bool(config.WATSONX_PROJECT_ID()))
print("Region URL      :", config.WATSONX_URL())
print("Model           :", config.WATSONX_MODEL_ID())
llm = GraniteLLM()
if not llm.available:
    raise SystemExit(f"FAILED to initialise watsonx.ai -> {llm.last_error}")
out = llm.generate("Reply with the single word: READY", 10)
print("Granite replied :", out)
print("SUCCESS" if out else f"FAILED -> {llm.last_error}")
