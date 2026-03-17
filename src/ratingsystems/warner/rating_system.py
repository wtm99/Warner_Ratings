import csv

from ratingsystems import Rating, RatingSystem, Game, Stat


class WarnerRatingSystem(RatingSystem):
    name: str = "warner"

    def rate(self, games: list[Game]) -> Rating:
        with open('warner_score.csv') as f:
            csv_reader = csv.DictReader(f, delimiter=',')
            warner_rating = Rating({row['team']: Stat(int(row['warner_score'])) for row in csv_reader}, games, name='warner')

        return warner_rating