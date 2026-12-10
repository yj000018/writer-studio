import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Sortie statique dans web/ (Vercel, DY-53 et DY-70) ; chemins relatifs pour servir aussi l'artefact claude.ai.
export default defineConfig({
  plugins: [react()],
  base: './',
  build: { outDir: '../web', emptyOutDir: true, sourcemap: false },
  test: { environment: 'node' },
} as never);
