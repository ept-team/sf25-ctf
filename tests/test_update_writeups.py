import tempfile
import unittest
from pathlib import Path

from updateWriteups import generate_readme


class GenerateReadmeTest(unittest.TestCase):
    def test_generates_sorted_linked_contents_from_directories(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            writeups_dir = Path(temporary_directory) / "writeups"
            (writeups_dir / "Zeta" / "Second challenge").mkdir(parents=True)
            (writeups_dir / "alpha" / "beta challenge").mkdir(parents=True)
            (writeups_dir / "alpha" / "A challenge" / "alice").mkdir(parents=True)
            (writeups_dir / ".hidden" / "ignored").mkdir(parents=True)

            readme = generate_readme(writeups_dir)

        self.assertLess(readme.index("- [alpha](#alpha)"), readme.index("- [Zeta](#zeta)"))
        self.assertLess(readme.index("### alpha"), readme.index("### Zeta"))
        self.assertLess(readme.index("A challenge"), readme.index("beta challenge"))
        self.assertIn("- [A challenge](writeups/alpha/A%20challenge/)", readme)
        self.assertIn(
            "  - [alice](writeups/alpha/A%20challenge/alice/)",
            readme,
        )
        self.assertNotIn(".hidden", readme)


if __name__ == "__main__":
    unittest.main()