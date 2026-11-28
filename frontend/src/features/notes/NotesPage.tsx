import { NoteForm } from "./NoteForm.tsx";
import { NoteList } from "./NoteList.tsx";
import { useNotes } from "./useNotes.ts";

export function NotesPage() {
  const { notes, loading, error, saving, create, update, remove } = useNotes();

  return (
    <section className="notes">
      <div className="panel">
        <h2>新しいメモ</h2>
        <NoteForm submitLabel="追加" disabled={saving} onSubmit={create} />
      </div>
      <div className="panel">
        <h2>一覧</h2>
        {error ? (
          <p className="error" role="alert">
            {error}
          </p>
        ) : null}
        {loading ? <p className="empty">読み込み中…</p> : null}
        {!loading ? (
          <NoteList notes={notes} disabled={saving} onUpdate={update} onDelete={remove} />
        ) : null}
      </div>
    </section>
  );
}
