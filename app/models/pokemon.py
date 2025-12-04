from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field

class Training(BaseModel):
    ev_yield: str = Field(..., description="EV yield")
    catch_rate: str = Field(..., description="Catch rate")
    base_friendship: str = Field(..., description="Base Friendship")
    base_exp: str = Field(..., description="Base Exp")
    growth_rate: str = Field(..., description="Growth Rate")

class Breeding(BaseModel):
    egg_groups: List[str] = Field(..., description="Egg Groups")
    gender: str = Field(..., description="Gender distribution")
    egg_cycles: str = Field(..., description="Egg cycles")

class BaseStats(BaseModel):
    hp: int = Field(..., description="HP")
    attack: int = Field(..., description="Attack")
    defense: int = Field(..., description="Defense")
    sp_atk: int = Field(..., description="Sp. Atk")
    sp_def: int = Field(..., description="Sp. Def")
    speed: int = Field(..., description="Speed")
    total: int = Field(..., description="Total stats")

class Move(BaseModel):
    level: str = Field(..., description="Level learned")
    move: str = Field(..., description="Move name")
    type: str = Field(..., description="Move type")
    category: str = Field(..., description="Move category")
    power: str = Field(..., description="Power")
    accuracy: str = Field(..., description="Accuracy")

class Pokemon(BaseModel):
    national_no: str = Field(..., description="National Pokedex Number")
    name: str = Field(..., description="Pokemon Name")
    types: List[str] = Field(..., description="Types")
    species: str = Field(..., description="Species category")
    height: str = Field(..., description="Height")
    weight: str = Field(..., description="Weight")
    abilities: List[str] = Field(..., description="Abilities")
    training: Training = Field(..., description="Training data")
    breeding: Breeding = Field(..., description="Breeding data")
    base_stats: BaseStats = Field(..., description="Base Stats")
    type_defenses: Dict[str, float] = Field(..., description="Type defenses (Type -> Effectiveness)")
    evolution_chart: List[str] = Field(..., description="Evolution progression")
    pokedex_entries: Dict[str, str] = Field(..., description="Pokedex entries by game")
    moves_learned: List[Move] = Field(default_factory=list, description="Moves learned by level up")
    locations: Dict[str, List[str]] = Field(..., description="Locations by game")
    name_in_other_languages: Dict[str, str] = Field(..., description="Name in other languages")