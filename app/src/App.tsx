import { useEffect } from 'react';
import { HashRouter, Route, Routes } from 'react-router-dom';
import { useStudio } from './store';
import { loadCanon } from './data/canon';
import { SCHEMA } from './data/types';
import { detectBackend } from './backend';
import { Shell } from './components/Shell';
import { Piloter } from './pages/Piloter';
import { Atelier } from './pages/Atelier';
import { Maieute } from './pages/Maieute';
import { Lire } from './pages/Lire';
import { Livre } from './pages/Livre';
import { Noeud } from './pages/Noeud';

export function App() {
  const canon = useStudio((s) => s.canon);
  const error = useStudio((s) => s.error);
  const { setCanon, setError, setBackend, enqueue } = useStudio.getState();

  useEffect(() => {
    loadCanon()
      .then((c) => {
        if (c.schema !== SCHEMA) throw new Error(`canon.json au schéma ${c.schema}, l'application attend ${SCHEMA} : régénère-le avec tools/canon_appdata.py.`);
        setCanon(c);
        return detectBackend(enqueue).then((b) => {
          setBackend(b);
          // Retours visibles : l'état des envois déjà faits (séances passées comprises). Sans eux, l'app marche quand même.
          b.traces().then((t) => useStudio.getState().mergeTraces(t)).catch(() => undefined)
          .finally(() => useStudio.getState().setTracesReady());
        });
      })
      .catch((e: unknown) => setError(e instanceof Error ? e.message : String(e)));
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  if (error) return <div className="page"><div className="empty" role="alert"><b>Le canon n'a pas pu être chargé.</b><br />{error}</div></div>;
  if (!canon) return <div className="page"><div className="empty" aria-busy="true">Chargement du canon…</div></div>;
  return (
    <HashRouter>
      <Routes>
        <Route element={<Shell />}>
          <Route path="/maieute" element={<Maieute />} />
          <Route index element={<Piloter />} />
          <Route path="/livre/:id" element={<Livre />} />
          <Route path="/atelier/:unit?/:order?/:marche?" element={<Atelier />} />
          <Route path="/lire/:id?" element={<Lire />} />
          <Route path="/noeud/:id" element={<Noeud />} />
          <Route path="*" element={<Piloter />} />
        </Route>
      </Routes>
    </HashRouter>
  );
}
