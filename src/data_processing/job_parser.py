import re
from typing import Dict, List


class JobDescriptionParser:
    def parse_job_description(self, job_text: str) -> Dict:
        # Extract key sections
        requirements = self.extract_requirements(job_text)
        skills = self.extract_required_skills(job_text)
        experience = self.extract_experience_requirements(job_text)

        return {
            "raw_text": job_text,
            "requirements": requirements,
            "required_skills": skills,
            "experience_requirements": experience,
            "text_length": len(job_text),
        }

    def extract_requirements(self, text: str) -> List[str]:
        # Look for requirements sections
        patterns = [
            r"Requirements?:?\s*(.*?)(?=\n\n|\nResponsibilities|\nRequirements|$)",
            r"Qualifications?:?\s*(.*?)(?=\n\n|\nResponsibilities|\nQualifications|$)",
            r"Must have:?\s*(.*?)(?=\n\n|\nNice to have|\nResponsibilities|$)",
        ]

        requirements = []
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
            for match in matches:
                req_list = re.split(r"[•\n\t]+", match)
                requirements.extend([req.strip() for req in req_list if req.strip()])

        return requirements

    def extract_required_skills(self, text: str) -> List[str]:
        # Common tech skills patterns
        tech_skills = [
            "Python",
            "Java",
            "JavaScript",
            "TypeScript",
            "React",
            "Node.js",
            "AWS",
            "Docker",
            "Kubernetes",
            "SQL",
            "PostgreSQL",
            "MongoDB",
            "Git",
            "CI/CD",
            "Agile",
            "Scrum",
            "REST API",
            "GraphQL",
        ]

        found_skills = []
        text_lower = text.lower()

        for skill in tech_skills:
            if skill.lower() in text_lower:
                found_skills.append(skill)

        return found_skills

    def extract_experience_requirements(self, text: str) -> Dict:
        # Extract years of experience
        exp_pattern = r"(\d+)[\+\-\s]*years?\s*(?:of\s*)?(?:experience|exp)"
        matches = re.findall(exp_pattern, text, re.IGNORECASE)

        min_years = 0
        if matches:
            min_years = min([int(match) for match in matches])

        return {"min_years": min_years, "experience_mentions": matches}
