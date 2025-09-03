import unittest
from src.matching.resume_matcher import ResumeMatcher
import tempfile
import os

class TestResumeMatcher(unittest.TestCase):
    def setUp(self):
        self.matcher = ResumeMatcher()
    
    def test_resume_processing(self):
        # Create a sample resume
        sample_resume = """
        John Doe
        john.doe@email.com
        (555) 123-4567
        
        Experience:
        Senior Software Developer at Tech Corp (2020-2023)
        - Developed web applications using Python and React
        - Led team of 5 developers
        
        Skills:
        Python, React, JavaScript, SQL, AWS
        """
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(sample_resume)
            f.flush()
            
            try:
                parsed = self.matcher.resume_parser.parse_resume(f.name)
                self.assertIn('raw_text', parsed)
                self.assertIn('contact_info', parsed)
            finally:
                os.unlink(f.name)

if __name__ == '__main__':
    unittest.main()
