from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random

app = FastAPI(title="LOTR Quotes")

sitater = {
    1: "Vi kan ikke løse problemer med den typen tenkning vi brukte da vi kom opp med dem",
    2: "Lær som om du skal leve for alltid, lev som om du skal dø i morgen",
    3: "Når du gir glede til andre, får du mer glede tilbake. Du bør tenke godt over lykken du kan gi",
    4: "Veien til suksess og veien til feil er nesten helt lik",
    5: "I have nothing to offer but blood, toil, tears, and sweat",
    6: "Religion er opium for folket.",
    7: "Det er typisk norsk å være god",
    8: "Education is the most powerful weapon which you can use to change the world",
    9: "If you can dream it, you can do it",
    10: "Knowledge is power."
}

class GetQuote(BaseModel):
    quote: str

@app.get("/sitat", response_model=GetQuote)
def sitat():
    id = random.randint(1,len(sitater))
    return {"quote":sitater[id]}

