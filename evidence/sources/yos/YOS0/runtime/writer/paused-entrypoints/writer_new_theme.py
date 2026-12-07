#!/usr/bin/env python3
"""Barrière de migration : aucun thème ni ancien pipeline ne peut démarrer ici."""
import sys

if __name__ == "__main__":
    print("REFUS: lanceur Writer désactivé; aucun fournisseur réel ni migration autorisée.", file=sys.stderr)
    sys.exit(78)
