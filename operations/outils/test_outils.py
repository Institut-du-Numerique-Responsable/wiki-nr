"""Contrôle des outils sans serveur : python3 operations/outils/test_outils.py"""
import hashlib
from pathlib import Path
import unittest
from unittest import mock

import publier
import publish


def lot(texte='nouveau', base=5, langue='fr', **autres):
    return {'resume': 'essai', 'pages': [{'language': langue, 'title': 'T', 'base_revision': base, 'text': texte,
                                         'sha256': hashlib.sha256(texte.encode()).hexdigest(), **autres}]}


class Outils(unittest.TestCase):
    def lancer(self, contenu, en_ligne):
        with mock.patch.object(publish, 'page', side_effect=en_ligne), mock.patch.object(publish, 'editer') as editer:
            try:
                publish.publier(contenu)
            finally:
                self.appels = [a.args for a in editer.call_args_list]

    def test_publie_apres_controle(self):
        self.lancer(lot(), [(5, 'ancien'), (6, 'nouveau')])
        self.assertEqual(self.appels, [('fr', 'T', 5, 'essai'), ('fr', 'T', 5, 'essai', 'nouveau')])

    def test_ne_republie_pas(self):
        self.lancer(lot(), [(6, 'nouveau')])
        self.assertEqual(self.appels, [])

    def test_refus_sans_ecriture(self):
        for contenu, en_ligne in ((lot(), [(9, 'autre')]), (lot(langue='xx'), []), (lot(sha256='0'), []),
                                  (lot(texte=' '), []), (lot(base='5'), []), ({'resume': '', 'pages': []}, [])):
            with self.assertRaises(SystemExit):
                self.lancer(contenu, en_ligne)
            self.assertEqual(self.appels, [])

    def test_lot_archive_accepte(self):
        dossier = Path(__file__).parent.parent / 'publication/2026-12-27-liens-casses'
        contenu = publier.assembler(dossier, 'essai')
        publish.valider(contenu)
        self.assertEqual(len(contenu['pages']), 11)


if __name__ == '__main__':
    unittest.main()
