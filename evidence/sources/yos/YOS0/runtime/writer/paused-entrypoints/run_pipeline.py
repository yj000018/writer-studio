#!/usr/bin/env python3
"""Barrière de migration : aucune phase ancienne ne peut démarrer ici."""
import sys

if __name__ == "__main__":
    print("REFUS: pipeline désactivé; aucun fournisseur réel ni migration autorisée.", file=sys.stderr)
    sys.exit(78)
