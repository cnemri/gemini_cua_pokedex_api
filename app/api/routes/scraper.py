import queue
from fastapi import APIRouter, HTTPException
from app.core.agent import BrowserAgent
from app.services.computers.playwright.playwright import PlaywrightComputer
from app.models.pokemon import Pokemon
from app.api.schemas import PokemonNameRequest
from app.core.config import settings

router = APIRouter()

def _perform_scraping(identifier: str) -> Pokemon:
    """
    Shared logic to scrape pokemon details given an identifier (name).
    Uses Gemini Computer Use to navigate and search on the Pokemon Database.
    """
    base_url = "https://pokemondb.net/pokedex/all"
    query = (
        f"Go to {base_url}. "
        f"Type the following pokemon name: '{identifier}' to filter pokedex in the name area. "
        f"Click on the link corresponding to that Pokemon's name to go to its details page. "
        f"Once on the details page, extract all the following information: "
        f"National No, Name, Types, Species, Height, Weight, Abilities, "
        f"Training data (EV yield, Catch rate, Base Friendship, Base Exp, Growth Rate), "
        f"Breeding data (Egg Groups, Gender, Egg cycles), "
        f"Base Stats (HP, Attack, Defense, Sp. Atk, Sp. Def, Speed, Total), "
        f"Type Defenses (effectiveness), Evolution Chart, Pokedex Entries, "
        f"Moves learned by level up, Locations, and Name in other languages. "
        f"Save this extracted data to the database."
    )

    result_queue = queue.Queue()

    def on_pokemon_extracted(pokemon: Pokemon):
        result_queue.put(pokemon)

    try:
        # Initialize Playwright Environment
        env = PlaywrightComputer(
            screen_size=(settings.PLAYWRIGHT_SCREEN_WIDTH, settings.PLAYWRIGHT_SCREEN_HEIGHT),
            initial_url=base_url,
            highlight_mouse=not settings.PLAYWRIGHT_HEADLESS, # Highlight only if headed
        )

        with env as browser_computer:
            agent = BrowserAgent(
                browser_computer=browser_computer,
                query=query,
                model_name=settings.GEMINI_MODEL_NAME,
                verbose=True,
                output_callback=on_pokemon_extracted
            )
            
            agent.agent_loop()

        if not result_queue.empty():
            return result_queue.get()
        else:
            raise HTTPException(status_code=500, detail="Agent completed but no pokemon data was extracted.")

    except Exception as e:
        # In a real app, log this error properly
        print(f"Scraping failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/scrape/name", response_model=Pokemon)
def scrape_by_name(request: PokemonNameRequest):
    """
    Scrapes pokemon details given an English name.
    """
    return _perform_scraping(request.pokemon_name)