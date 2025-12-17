"""
Minimal Ollama client for generating job-specific resumes without importing the
full zlm package or langchain dependencies.
"""
import json
import requests


class LLMModel:
    def __init__(self, model_name="llama3", base_url="http://localhost:11434"):
        """Initialize the LLM model with the specified model name.

        Args:
            model_name (str): Name of the Ollama model to use (default: "llama3")
            base_url (str): Base URL for the local Ollama server
        """
        self.model_name = model_name
        self.base_url = base_url.rstrip("/")
        self.system_prompt = (
            "You are an AI assistant that helps optimize resumes for specific job descriptions. "
            "Modify the given resume to better match the provided job description. "
            "Focus on highlighting relevant skills and experiences that align with the job requirements. "
            "Return only the modified resume in JSON format."
        )

    def _generate(self, prompt: str) -> str:
        """Call the local Ollama HTTP API to generate a response."""
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "system": self.system_prompt,
            "stream": False,
            # You can add additional params here if needed, e.g., temperature, top_p, etc.
        }
        resp = requests.post(url, json=payload, timeout=600)
        resp.raise_for_status()
        data = resp.json()
        return data.get("response", "").strip()

    def generate_resume(self, resume_json, job_description):
        """Generate a job-specific resume based on the original resume and job description.

        Args:
            resume_json (str): The original resume in JSON format
            job_description (str): The job description to optimize the resume for

        Returns:
            str: The optimized resume as a JSON string (best-effort)
        """
        prompt = (
            "Original Resume (JSON):\n" + str(resume_json) + "\n\n" +
            "Job Description:\n" + str(job_description) + "\n\n" +
            "Please optimize the above resume to better match the job description. "
            "Focus on highlighting the most relevant skills and experiences. "
            "Return only the optimized resume in the same JSON format as the original."
        )

        content = self._generate(prompt)

        # Best-effort to ensure JSON string is returned
        try:
            parsed = json.loads(content)
            return json.dumps(parsed, ensure_ascii=False)
        except Exception:
            # If model didn't return strict JSON, return raw content; caller can handle
            return content
