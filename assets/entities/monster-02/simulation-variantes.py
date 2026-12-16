"""Simulation hors Studio. Le directeur fournit les inspections déjà prévues."""
from dataclasses import dataclass
from random import Random
from collections import Counter

@dataclass(frozen=True)
class Inspection:
    lieu: str
    progression: float
    repit: bool = False
    depart: bool = False
    barricade: bool = False
    abri_verifie: bool = False

class Variantes:
    def __init__(self, seed):
        self.rng = Random(seed)
        self.derniere = None
        self.pause = False

    def choisir(self, inspection):
        i = inspection
        assert i.lieu in ('pont', 'vitre') and 0 <= i.progression <= 1
        if i.repit or (i.lieu == 'vitre' and i.barricade):
            return 'ignorer'
        if i.depart:
            return 'normal'
        if self.pause:
            self.pause = False
            return 'normal'
        choix = []
        if i.lieu == 'pont' and i.progression >= .25 and i.abri_verifie:
            choix.append('interruption')
        if i.lieu == 'vitre' and i.progression >= .5:
            choix.append('contre-regard')
            if i.progression >= .75 and i.abri_verifie:
                choix.append('oblique')
        if not choix or self.rng.random() >= .35:
            return 'normal'
        if len(choix) > 1 and self.derniere in choix:
            choix.remove(self.derniere)
        self.derniere = self.rng.choice(choix)
        self.pause = True
        return self.derniere

if __name__ == '__main__':
    total = Counter()
    for seed in range(1000):
        rng = Random(10000+seed)
        regles = Variantes(seed)
        precedente = None
        for n in range(40):
            i = Inspection(rng.choice(('pont','vitre')),n/39,repit=n in (8,9,29),
                           depart=n==39,barricade=rng.random()<.2,abri_verifie=rng.random()<.8)
            action = regles.choisir(i)
            total[action] += 1
            if i.repit or (i.lieu == 'vitre' and i.barricade):
                assert action == 'ignorer'
                continue
            assert action != 'ignorer'
            if i.depart or precedente not in (None,'normal') or i.progression < .25:
                assert action == 'normal'
            if action == 'interruption':
                assert i.lieu == 'pont' and i.abri_verifie
            if action == 'oblique':
                assert i.lieu == 'vitre' and i.abri_verifie and i.progression >= .75
            if action == 'contre-regard':
                assert i.lieu == 'vitre' and i.progression >= .5
            precedente = action
    assert len(total) == 5
    print(total)
