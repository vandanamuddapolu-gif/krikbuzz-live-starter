from django.db import models


class Match(models.Model):
    # Text id, because the brief needs a match with id "demo"
    id = models.CharField(primary_key=True, max_length=50)
    team_a = models.CharField(max_length=50)
    team_b = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.team_a} vs {self.team_b}"


class Ball(models.Model):
    match = models.ForeignKey(
        Match, on_delete=models.CASCADE, related_name="balls")
    # 1, 2, 3... A reconnecting fan asks for balls after their last seq
    seq = models.PositiveIntegerField()
    runs = models.PositiveSmallIntegerField(default=0)
    is_wicket = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["seq"]
        constraints = [
            # The same ball cannot be saved twice
            models.UniqueConstraint(
                fields=["match", "seq"], name="unique_ball_seq")
        ]

    def __str__(self):
        return f"{self.match_id} ball {self.seq}"
