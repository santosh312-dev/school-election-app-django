from django.db import models

class Candidate(models.Model):
    CATEGORY_CHOICES = [
        ('Prefect Boy', 'Prefect Boy'),
        ('Prefect Girl', 'Prefect Girl'),
        ('Vice Prefect Boy', 'Vice Prefect Boy'),
        ('Vice Prefect Girl', 'Vice Prefect Girl'),
        ('Red House Captain', 'Red House Captain'),
        ('Red House Vice Captain', 'Red House Vice Captain'),
        ('Green House Captain', 'Green House Captain'),
        ('Green House Vice Captain', 'Green House Vice Captain'),
        ('Blue House Captain', 'Blue House Captain'),
        ('Blue House Vice Captain', 'Blue House Vice Captain'),
        ('Yellow House Captain', 'Yellow House Captain'),
        ('Yellow House Vice Captain', 'Yellow House Vice Captain'),
        ('Yellow House Middle Captain','Yellow House Middle Captain'),
        ('Green House Middle Captain','Green House Middle Captain'),
        ('Red House Middle Captain','Red House Middle Captain'),
        ('Blue House Middle Captain','Blue House Middle Captain'),
        
    ]

    # Name of the candidate
    name = models.CharField(max_length=100)
    
    # Image of the candidate
    photo = models.ImageField(upload_to='candidate_photos/', null=True, blank=True)
    
    # Category of the candidate
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    
    def __str__(self):
        return f"{self.name} - {self.category}"



class CandidateVote(models.Model):
    candidate_name = models.CharField(max_length=255)  # Store the candidate's name
    category = models.CharField(max_length=255)  # Store the category (e.g., Prefect Boy, Vice Prefect, etc.)
    vote_count = models.IntegerField(default=0)  # Store the number of votes, default is 0

    def __str__(self):
        return f'{self.candidate_name} ({self.category}) - {self.vote_count} votes'

    class Meta:
        verbose_name = 'Candidate Vote'
        verbose_name_plural = 'Candidate Votes'
