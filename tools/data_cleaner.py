import re
import argparse

class LeadDataCleaner:
    def __init__(self):
        # Professional titles to remove from First Name fields
        self.titles_to_strip = [
            r',?\s?PhD', r',?\s?MBA', r',?\s?PE', r',?\s?MD', 
            r',?\s?MSc', r',?\s?MA', r',?\s?PMP', r',?\s?CFA'
        ]
        
    def clean_name(self, name):
        """
        Cleans LinkedIn names. 
        Example: 'Yunus Bahattin, PhD ✨' -> 'Yunus Bahattin'
        """
        if not name:
            return ""
        
        # 1. Strip Emojis
        clean = name.encode('ascii', 'ignore').decode('ascii').strip()
        
        # 2. Strip Professional Titles
        for title in self.titles_to_strip:
            clean = re.sub(title, '', clean, flags=re.IGNORECASE)
            
        # 3. Strip empty parentheses
        clean = re.sub(r'\(\s*\)', '', clean)
        
        # 4. Fix Case (YUNUS -> Yunus)
        if clean.isupper():
            clean = clean.title()
            
        # 4. Remove extra whitespace
        clean = " ".join(clean.split())
        
        return clean.strip()

    def clean_company(self, company):
        """
        Cleans Company names for better LLM context.
        Example: 'Google Inc.' -> 'Google'
        """
        if not company:
            return ""
        
        suffixes = [r'\sInc\.?', r'\sLtd\.?', r'\sLLC', r'\sCorp\.?', r'\sS\.A\.?']
        clean = company
        for suffix in suffixes:
            clean = re.sub(suffix, '', clean, flags=re.IGNORECASE)
            
        return clean.strip()

if __name__ == "__main__":
    cleaner = LeadDataCleaner()
    
    # Example usage
    test_data = [
        {"name": "Yunus Bahattin, PhD ✨", "company": "Google Inc."},
        {"name": "JOHN DOE", "company": "DATA TECH LLC"},
        {"name": "Jane Smith (MSc)", "company": "Innovate Corp."}
    ]
    
    print(f"{'Original Name':<25} | {'Cleaned Name':<20} | {'Cleaned Company'}")
    print("-" * 65)
    for data in test_data:
        c_name = cleaner.clean_name(data['name'])
        c_comp = cleaner.clean_company(data['company'])
        # Handle printing original name which might have emojis that break some terminals
        safe_orig = data['name'].encode('ascii', 'ignore').decode('ascii')
        print(f"{safe_orig:<25} | {c_name:<20} | {c_comp}")
