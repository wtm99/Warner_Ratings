from ratingsystems import Prediction, Predictor, Rating


class WarnerPredictor(Predictor):

    name: str = "warner"

    def predict(self, team: str, opponent: str) -> Prediction:
        diff = self.rating.get_value(team) - self.rating.get_value(opponent)
        odds = 1.0 / (1 + pow(10, -diff / self.rating.stdev))

        return Prediction(
            team,
            opponent,
            line=0,
            odds=odds,
            team_score=0,
            opponent_score=0,
        )