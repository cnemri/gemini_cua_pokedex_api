from pydantic import BaseModel, Field

class PokemonNameRequest(BaseModel):
    pokemon_name: str = Field(..., description="The English name of the Pokemon")