import io
import os
import random
import tempfile
import unittest

from unittest.mock import patch

from faker.cli import Command


class TestCLIArgParsing(unittest.TestCase):
    def test_cli_include_argument_parsing(self):
        """Test that the include flag correctly differentiates between a provider and the fake command."""
        cmd = Command(["faker", "-i", "my.provider", "profile"])

        with patch("faker.cli.Faker"), patch("faker.cli.print_doc") as mock_print_doc:
            cmd.execute()

            # Verify that 'my.provider' is treated as an include and 'profile' is not.
            call_args = mock_print_doc.call_args
            kwargs = call_args[1]
            includes = kwargs.get("includes")

            self.assertIn("my.provider", includes)
            self.assertNotIn("profile", includes)

    def test_repeat_preserves_seeded_output_and_global_random_state(self):
        before = random.getstate()
        with patch("faker.cli.print_doc") as output:
            Command(["faker", "--seed", "42", "--repeat", "3", "name"]).execute()

        reference = random.Random(42)
        actual = [call.kwargs["seed"] for call in output.call_args_list]
        self.assertEqual(actual, [reference.random() for _ in range(3)])
        self.assertEqual(random.getstate(), before)

    def test_cli_multiple_includes(self):
        """Test that multiple include flags are correctly accumulated."""
        cmd = Command(["faker", "-i", "p1", "-i", "p2", "profile"])

        with patch("faker.cli.Faker"), patch("faker.cli.print_doc") as mock_print_doc:
            cmd.execute()
            kwargs = mock_print_doc.call_args[1]
            includes = kwargs.get("includes")
            self.assertEqual(includes, ["p1", "p2"])

    def test_output_file(self):
        """-o writes to the given file and closes it."""
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out.txt")
            with patch("faker.cli.print_doc") as print_doc:
                Command(["faker", "-o", path, "--repeat", "2", "--sep", "SEP", "name"]).execute()

            output = print_doc.call_args.kwargs["output"]
            self.assertEqual(output.name, path)
            self.assertTrue(output.closed)
            with open(path) as f:
                self.assertEqual(f.read(), "SEP\nSEP\n")

    def test_output_dash_is_stdout(self):
        stdout = io.StringIO()
        with patch("sys.stdout", stdout), patch("faker.cli.print_doc") as print_doc:
            Command(["faker", "-o", "-", "name"]).execute()

        self.assertIs(print_doc.call_args.kwargs["output"], stdout)
        self.assertFalse(stdout.closed)

    def test_output_file_that_cannot_be_opened(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "missing", "out.txt")
            with patch("sys.stderr", io.StringIO()) as stderr, self.assertRaises(SystemExit) as exit_info:
                Command(["faker", "-o", path, "name"]).execute()

        self.assertEqual(exit_info.exception.code, 2)
        self.assertIn(f"can't open '{path}'", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
