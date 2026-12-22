from django.db import models

class Edital(models.Model):
    fonte = models.CharField(max_length=50, default='IMD')
    id_origem = models.PositiveIntegerField()          # o id de /visualizar/<id>
    codigo = models.CharField(max_length=20)           # ex.: "04/2026"
    titulo = models.CharField(max_length=500)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['fonte', 'id_origem'], name='edital_unico_por_fonte'
            ),
        ]

    def __str__(self):
        return f'{self.codigo} - {self.titulo}'