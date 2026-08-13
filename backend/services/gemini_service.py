import os
import json
import re
import logging
import google.generativeai as genai

logger = logging.getLogger(__name__)

class GeminiService:
    def __init__(self, api_key: str = None):
        """Initialize with API key. Falls back to env var GEMINI_API_KEY."""
        self.api_key = api_key or os.environ.get('GEMINI_API_KEY', '')
        self.model = None
        self._configure()
    
    def _configure(self):
        """Configure the Gemini API."""
        if self.api_key:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-2.0-flash')
                logger.info("Gemini API configured successfully.")
            except Exception as e:
                logger.error(f"Failed to configure Gemini API: {e}")
                self.model = None
    
    def is_configured(self) -> bool:
        """Check if API key is configured."""
        return bool(self.api_key) and self.model is not None

    def generate_safety_recommendations(self, disaster_type: str, severity: int, description: str) -> dict:
        """
        Generate comprehensive safety recommendations using Gemini.
        Returns a dict with immediate_actions, safety_tips, emergency_contacts, do_list, dont_list, and summary.
        Falls back to pre-built recommendations if API fails.
        """
        if not self.is_configured():
            logger.warning("Gemini API not configured, using fallback recommendations.")
            return self._get_fallback_recommendations(disaster_type)

        prompt = f'''You are an expert disaster management advisor. Based on the following emergency situation, provide detailed safety recommendations.

        Disaster Type: {disaster_type}
        Severity Level: {severity}/5
        Situation Description: {description}

        Please provide your response in the following exact JSON format without any markdown blocks or additional text:
        {{
            "immediate_actions": ["action1", "action2", ...],
            "safety_tips": ["tip1", "tip2", ...],
            "emergency_contacts": ["contact1", "contact2", ...],
            "do_list": ["do1", "do2", ...],
            "dont_list": ["dont1", "dont2", ...],
            "summary": "Brief summary of the situation and overall guidance"
        }}'''

        try:
            response = self.model.generate_content(prompt)
            # Try to extract JSON if it was wrapped in markdown blocks
            content = response.text
            json_match = re.search(r'```(?:json)?\s*(.*?)\s*```', content, re.DOTALL)
            if json_match:
                content = json_match.group(1)
            
            result = json.loads(content)
            
            # Ensure all required keys exist
            required_keys = ['immediate_actions', 'safety_tips', 'emergency_contacts', 'do_list', 'dont_list', 'summary']
            for key in required_keys:
                if key not in result:
                    result[key] = [] if key != 'summary' else "No summary provided."
                    
            return result
            
        except Exception as e:
            logger.error(f"Error generating recommendations with Gemini: {e}")
            return self._get_fallback_recommendations(disaster_type)

    def generate_evacuation_plan(self, disaster_type: str, location: str = '') -> str:
        """Generate an evacuation plan as formatted text."""
        if not self.is_configured():
            return f"Evacuation Plan for {disaster_type} at {location}:\n\n1. Stay calm and alert.\n2. Follow local authority instructions immediately.\n3. Grab your emergency kit.\n4. Proceed to the nearest designated shelter via safe routes."

        prompt = f'''You are an expert emergency response coordinator.
        Generate a clear, step-by-step evacuation plan for a {disaster_type} occurring at or near {location}.
        Format the response using clear headings and bullet points. Include steps for preparation, evacuation execution, and post-evacuation.
        '''

        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating evacuation plan with Gemini: {e}")
            return f"Evacuation Plan for {disaster_type} at {location}:\n\n1. Stay calm and alert.\n2. Follow local authority instructions immediately.\n3. Grab your emergency kit.\n4. Proceed to the nearest designated shelter via safe routes."

    def _get_fallback_recommendations(self, disaster_type: str) -> dict:
        """Return pre-built fallback recommendations for common disaster types."""
        dt_lower = disaster_type.lower()
        
        fallback_db = {
            'earthquake': {
                "immediate_actions": [
                    "Drop, cover, and hold on.",
                    "If indoors, stay away from windows and heavy furniture.",
                    "If outdoors, move to an open area away from buildings and power lines.",
                    "If driving, pull over to a safe location and stay inside the vehicle.",
                    "Protect your head and neck."
                ],
                "safety_tips": [
                    "Expect aftershocks and remain vigilant.",
                    "Listen to a battery-operated radio for emergency information.",
                    "Check for gas leaks and turn off utilities if you smell gas.",
                    "Use flashlights instead of matches to avoid igniting gas leaks.",
                    "Wear sturdy shoes to protect your feet from debris."
                ],
                "emergency_contacts": ["911", "Local Emergency Management", "Red Cross"],
                "do_list": [
                    "Follow official instructions.",
                    "Check on neighbors, especially the elderly.",
                    "Conserve battery power on your phone.",
                    "Use stairs instead of elevators.",
                    "Secure heavy items in your home after the initial shock."
                ],
                "dont_list": [
                    "Do not use elevators.",
                    "Do not light matches or use lighters.",
                    "Do not enter damaged buildings.",
                    "Do not spread rumors or unverified information.",
                    "Do not drive unless it is absolutely necessary."
                ],
                "summary": "An earthquake has occurred. Protect yourself from falling debris, anticipate aftershocks, and await official instructions."
            },
            'flood': {
                "immediate_actions": [
                    "Move immediately to higher ground.",
                    "Evacuate if instructed to do so by local authorities.",
                    "Avoid walking or driving through flood waters.",
                    "Turn off utilities at the main switches or valves if instructed.",
                    "Disconnect electrical appliances."
                ],
                "safety_tips": [
                    "Six inches of moving water can knock you down, avoid it.",
                    "Do not touch electrical equipment if you are wet or standing in water.",
                    "Listen to NOAA Weather Radio or local alerts.",
                    "Boil water before drinking if authorities issue a boil water advisory.",
                    "Avoid floodwaters as they may be contaminated or electrically charged."
                ],
                "emergency_contacts": ["911", "Coast Guard", "Local Emergency Management"],
                "do_list": [
                    "Prepare an emergency go-bag.",
                    "Follow marked evacuation routes.",
                    "Keep family and pets close.",
                    "Monitor local news and weather apps.",
                    "Move valuable items to higher floors."
                ],
                "dont_list": [
                    "Do not drive into flooded areas (Turn Around Don't Drown).",
                    "Do not ignore evacuation orders.",
                    "Do not return home until authorities say it is safe.",
                    "Do not eat food that has come into contact with floodwater.",
                    "Do not try to cross flowing streams on foot."
                ],
                "summary": "Flooding poses significant drowning and contamination risks. Seek high ground immediately and avoid floodwaters."
            }
        }

        # Default fallback for unlisted types
        default_recommendations = {
            "immediate_actions": [
                "Assess your surroundings for immediate danger.",
                "Seek secure shelter or evacuate if necessary.",
                "Tune in to local news or emergency broadcasts.",
                "Gather your emergency supply kit.",
                "Establish communication with family members."
            ],
            "safety_tips": [
                "Stay calm and do not panic.",
                "Follow the instructions of local authorities and emergency personnel.",
                "Keep emergency numbers easily accessible.",
                "Conserve your phone's battery life.",
                "Avoid unnecessary travel."
            ],
            "emergency_contacts": ["911", "Local Authorities", "Red Cross"],
            "do_list": [
                "Stay informed through official channels.",
                "Help others if you can do so safely.",
                "Keep away from the disaster area unless requested to assist.",
                "Ensure your pets are secure and safe.",
                "Check your home for damage if it is safe to do so."
            ],
            "dont_list": [
                "Do not put yourself in danger to save property.",
                "Do not tie up emergency phone lines unless it's a life-threatening situation.",
                "Do not spread unverified rumors.",
                "Do not ignore official warnings.",
                "Do not use equipment like generators indoors."
            ],
            "summary": "An emergency situation is ongoing. Prioritize personal safety, stay informed, and follow the guidance of emergency responders."
        }

        # Return specific fallback if available, else default
        for key, value in fallback_db.items():
            if key in dt_lower:
                return value
                
        return default_recommendations
