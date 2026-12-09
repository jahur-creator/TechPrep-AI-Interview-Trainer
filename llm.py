"""IBM watsonx.ai (Granite) client with a safe offline fallback.

If credentials or the SDK are missing, `mode` is "offline" and generate()
returns None, so the app still runs (keyword-based scoring) for demos/tests.
"""
import config


class GraniteLLM:
    def __init__(self):
        self.model = None
        self.mode = "offline"
        self.last_error = ""
        key, project = config.WATSONX_API_KEY(), config.WATSONX_PROJECT_ID()
        if not (key and project):
            self.last_error = "IBM_CLOUD_API_KEY / WATSONX_PROJECT_ID not set"
            return
        try:
            from ibm_watsonx_ai import Credentials
            from ibm_watsonx_ai.foundation_models import ModelInference
            self.model = ModelInference(
                model_id=config.WATSONX_MODEL_ID(),
                credentials=Credentials(url=config.WATSONX_URL(), api_key=key),
                project_id=project,
            )
            self.mode = "watsonx"
        except Exception as exc:  # SDK missing or bad credentials
            self.last_error = f"{type(exc).__name__}: {exc}"

    @property
    def available(self) -> bool:
        return self.mode == "watsonx"

    def generate(self, prompt: str, max_new_tokens: int = 400):
        """Return generated text, or None on any failure (caller falls back).

        Granite 4 models are chat models, so try the chat endpoint first and
        fall back to plain text generation for older SDKs / models.
        """
        if not self.available:
            return None
        try:
            resp = self.model.chat(
                messages=[{"role": "user", "content": [{"type": "text", "text": prompt}]}],
                params={"max_tokens": max_new_tokens, "temperature": 0},
            )
            return resp["choices"][0]["message"]["content"]
        except Exception as chat_exc:
            try:
                params = {"decoding_method": "greedy", "max_new_tokens": max_new_tokens}
                return self.model.generate_text(prompt=prompt, params=params)
            except Exception as exc:
                self.last_error = f"chat: {type(chat_exc).__name__}: {chat_exc} | text: {type(exc).__name__}: {exc}"
                return None
