import unittest

from jeu import scenes


class ScenesTestCase(unittest.TestCase):
    def test_entree_est_la_scene_de_depart(self):
        self.assertIn("entree", scenes)

    def test_chaque_destination_existe(self):
        for scene in scenes.values():
            for _, destination in scene["options"].values():
                with self.subTest(destination=destination):
                    self.assertIn(destination, scenes)


if __name__ == "__main__":
    unittest.main()
