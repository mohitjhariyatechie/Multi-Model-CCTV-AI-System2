from model.person_model import detect as person_detect
from model.fire_model import detect as fire_detect
from model.weapons_model import detect as weapon_detect

def run_all_models(frame):
    return {
        "person": person_detect(frame),
        "fire": fire_detect(frame),
        "weapon": weapon_detect(frame)
    }
