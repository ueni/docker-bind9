import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BindReleaseTest(unittest.TestCase):
    def test_install_from_stable_ppa(self):
        dockerfile = (ROOT / 'Dockerfile').read_text()
        builder = dockerfile.split('FROM scratch', 1)[0].replace('\\\n', ' ')
        commands = [command.strip().split() for command in re.split(r'&&|\n', builder)]
        prereqs = ['apt-get', 'install', '-y', 'software-properties-common', 'ca-certificates']
        ppa = ['add-apt-repository', '-y', '--no-update', 'ppa:isc/bind']
        bind = ['apt-get', 'install', '-y', 'binutils', 'bind9', 'bind9-utils']
        for command in (prereqs, ppa, bind):
            self.assertIn(command, commands)
        self.assertLess(commands.index(prereqs), commands.index(ppa))
        self.assertLess(commands.index(ppa), commands.index(bind))
        self.assertIn(['apt-get', 'update', '--error-on=any'], commands[commands.index(ppa) + 1:commands.index(bind)])

    def test_runtime_stage(self):
        dockerfile = (ROOT / 'Dockerfile').read_text()
        runtime = dockerfile.split('FROM scratch\n', 1)[1]
        self.assertEqual(runtime.splitlines()[0], 'COPY --from=builder /rootfs/ /')
        self.assertNotRegex(runtime, r'(?m)^RUN\b')
        self.assertNotRegex(runtime, r'(?m)^FROM\b')
        for package in ('software-properties-common', 'ca-certificates', 'ppa:isc/bind'):
            self.assertNotIn(package, runtime)

    def test_assembly_version(self):
        version = dict(line.split('=', 1) for line in (ROOT / 'assembly.info').read_text().splitlines())
        self.assertEqual(tuple(version[key] for key in ('VERSION_MAJOR', 'VERSION_FEATURE', 'VERSION_BUGFIX')), ('2', '2', '0'))


if __name__ == '__main__':
    unittest.main()
