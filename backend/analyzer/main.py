from dotenv import load_dotenv
load_dotenv(override=True)

import os
from .schemas import JdExtraction, VagueMatch, ListSkillMatch, GapExplanation
from .normalize import normalize

print(normalize("Postgres"))
print(normalize("K8s"))
print(normalize("Kondhwa"))