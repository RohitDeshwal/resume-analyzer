import json
import os
from typing import Dict, List, Optional

from openai import OpenAI
from pydantic import BaseModel, ValidationError


class JobMatchAnalysis(BaseModel):
    overall_match_score: Optional[int] = None
    matching_skills: Optional[List[str]] = None
    missing_skills: Optional[List[str]] = None
    experience_relevance: Optional[str] = None
    strengths: Optional[List[str]] = None
    areas_of_concern: Optional[List[str]] = None
    contact_info: Optional[Dict[str, str]] = None


class LLMProcessor:

    def __init__(self, api_key: Optional[str] = None):
        self.client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))

    def analyze_job_match(self, resume_data: str, job_description: str) -> Dict:
        prompt = f"""
        Analyze how well this candidate matches the job requirements:

        Candidate Profile:
        {resume_data}

        Job Description:
        {job_description}

        Provide analysis in the following JSON format:
        {{
            "overall_match_score": <integer between 0-100>,
            "matching_skills": ["skill1", "skill2", "skill3"],
            "missing_skills": ["skill1", "skill2", "skill3"],
            "experience_relevance": "<string description>",
            "strengths": ["strength1", "strength2", "strength3"],
            "areas_of_concern": ["concern1", "concern2", "concern3"],
            "contact_info": {{"email": "<email>", "phone": "<phone>"}}
        }}

        Important:
        - matching_skills, missing_skills, strengths, and areas_of_concern must be arrays of strings
        - overall_match_score must be an integer between 0-100
        - If any information is not available, use null for that field
        - Return only valid JSON, no additional text
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=1024,
            )
            content = response.choices[0].message.content

            # Clean up the response - remove any markdown code blocks
            if content.startswith("```json"):
                content = content[7:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()

            try:
                data = json.loads(content)
                parsed = JobMatchAnalysis(**data)
                return parsed.model_dump()
            except json.JSONDecodeError as je:
                print(f"JSON decode error: {je}")
                return {"json_error": str(je), "raw_content": content}
            except ValidationError as ve:
                print(f"Validation error: {ve}")
                # Try to fix common issues automatically
                try:
                    # Convert string values to lists where expected
                    if isinstance(data.get("areas_of_concern"), str):
                        data["areas_of_concern"] = [data["areas_of_concern"]]
                    if isinstance(data.get("matching_skills"), str):
                        data["matching_skills"] = [data["matching_skills"]]
                    if isinstance(data.get("missing_skills"), str):
                        data["missing_skills"] = [data["missing_skills"]]
                    if isinstance(data.get("strengths"), str):
                        data["strengths"] = [data["strengths"]]

                    parsed = JobMatchAnalysis(**data)
                    return parsed.model_dump()
                except Exception:
                    return {
                        "validation_error": str(ve),
                        "raw_content": content,
                        "parsed_data": data,
                    }
        except Exception as e:
            print(f"Error analyzing match: {e}")
            return {"error": str(e)}
