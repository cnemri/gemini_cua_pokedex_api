from typing import List, Dict, Any, Union
import json
from google import genai
from google.genai import types
from app.models.pokemon import Pokemon, Training, Breeding, BaseStats, Move
from app.core.config import settings

def save_scraped_pokemon_data(pokemon: Dict[str, Any]) -> Pokemon:
    """
    Extracts pokemon data scraped from the Pokemon Database and returns it as a structured object.
    
    This function is designed to be called by the AI agent.
    """
        
    data_to_process = pokemon
    if isinstance(pokemon, Pokemon):
        data_to_to_process = pokemon.model_dump()

    try:
        # Use Gemini Flash to ensure structure
        client = genai.Client(
            vertexai=settings.USE_VERTEXAI,
            project=settings.VERTEXAI_PROJECT,
            location=settings.VERTEXAI_LOCATION,
            api_key=settings.GEMINI_API_KEY if not settings.USE_VERTEXAI else None
        )
        
        # Clean the data to ensure it can be serialized to JSON
        # (sometimes data might contain non-serializable types if coming from internal objects)
        # Since it comes from API JSON or Pydantic dump, it should be fine.
        
        prompt = f"""
        You are a data extraction assistant.
        Your task is to take the provided raw data and strictly format it according to the schema.
        Ensure all fields are present and correctly typed (e.g. locations must be a list of strings).
        Fix any obvious data issues (e.g. single string where list is expected).
        
        Raw Data:
        {json.dumps(data_to_process, default=str)}
        """
        
        response = client.models.generate_content(
            model='gemini-2.5-flash', # Using Flash for speed/cost
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=Pokemon
            )
        )
        
        if not response.candidates or not response.candidates[0].content.parts:
             raise ValueError("Model failed to generate structured content.")
             
        return response.parsed

    except Exception as e:
        print(f"Error during LLM structuring: {e}")
        # Fallback: try to parse directly if LLM fails (e.g. quota issues)
        if isinstance(pokemon, Pokemon):
            return pokemon
        return Pokemon(**pokemon)
