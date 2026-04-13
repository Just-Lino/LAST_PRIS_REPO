from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Tour:
    tour_id: int
    country: str
    city: str
    budget_min: int
    visa_required: bool
    rest_type: str          # "beach" или "mountain"
    description: str
    popularity: int = 50    # от 0 до 100

    def __str__(self):
        visa = "Нужна виза" if self.visa_required else "Виза не нужна"
        return f"{self.country} — {self.city} ({self.rest_type}) | от {self.budget_min:,} ₸ | {visa}"


@dataclass
class Review:
    review_id: int
    destination: str
    text: str
    rating: float