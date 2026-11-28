import { HealthBadge } from "./components/HealthBadge.tsx";
import { NotesPage } from "./features/notes/NotesPage.tsx";

export function App() {
  return (
    <div className="app">
      <header className="topbar">
        <div>
          <p className="eyebrow">Sample</p>
          <h1>メモ</h1>
        </div>
        <HealthBadge />
      </header>
      <main>
        <NotesPage />
      </main>
    </div>
  );
}
