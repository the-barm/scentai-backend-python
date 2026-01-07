from typing import List
from app.models.schemas import PerfumeRecommendation


class PerfumeRepository:
    @staticmethod
    def get_sample_perfumes() -> List[PerfumeRecommendation]:
        """Get sample perfume recommendations"""
        return [
            PerfumeRecommendation(
                name="Bleu de Chanel",
                brand="Chanel",
                price=135.0
            ),
            PerfumeRecommendation(
                name="La Vie Est Belle",
                brand="Lancôme",
                price=120.0
            ),
            PerfumeRecommendation(
                name="Acqua di Gio",
                brand="Giorgio Armani",
                price=98.0
            ),
            PerfumeRecommendation(
                name="Santal 33",
                brand="Le Labo",
                price=198.0
            ),
            PerfumeRecommendation(
                name="Black Opium",
                brand="Yves Saint Laurent",
                price=110.0
            )
        ]
