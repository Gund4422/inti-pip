# -*- coding: utf-8 -*-
#!/usr/bin/env python3
import argparse, subprocess, random, sys, requests
from importlib.metadata import distributions

def get_installed():
    """Return a set of installed package names (lowercase)."""
    return {dist.metadata["Name"].lower() for dist in distributions() if dist.metadata.get("Name")}

def run_real_pip(args):
    subprocess.run([sys.executable, "-m", "pip"] + args)

def random_install(count=1):
    print(f"?? Installing {count} random packages from PyPI...")
    r = requests.get("https://pypi.org/simple/")
    pkgs = [line.split(">")[1].split("<")[0] for line in r.text.splitlines() if "<a href" in line]
    for i in range(count):
        pkg = random.choice(pkgs)
        print(f"?? [{i+1}/{count}] Installing random package: {pkg}")
        subprocess.run([sys.executable, "-m", "pip", "install", pkg])

def inti_search(prefix):
    installed = get_installed()
    print(f"?? Searching for packages starting with '{prefix}' not installed yet...")
    r = requests.get("https://pypi.org/simple/")
    for line in r.text.splitlines():
        if line.lower().startswith("<a href") and f">{prefix.lower()}" in line.lower():
            name = line.split(">")[1].split("<")[0]
            if name.lower() not in installed:
                print("-", name)

def main():
    parser = argparse.ArgumentParser(prog="inti-pip", description="Inti's chaotic fork of pip ??")
    subparsers = parser.add_subparsers(dest="command")

    # mimic pip commands
    for cmd in ["install","uninstall","list","show","freeze","search","debug","help"]:
        subparsers.add_parser(cmd)

    parser.add_argument("--random", nargs="?", const=1, type=int,
                        help="Install N random packages from PyPI")

    args, unknown = parser.parse_known_args()

    if args.random is not None:
        random_install(args.random)
    elif args.command == "search" and unknown:
        inti_search(unknown[0])
    else:
        run_real_pip(sys.argv[1:])

if __name__ == "__main__":
    main()
