import { useState } from "react";

import type { Note, NoteCreate } from "../../api/types.ts";
import { NoteForm } from "./NoteForm.tsx";

type NoteListProps = {
  notes: Note[];
  disabled?: boolean;
  onUpdate: (id: string, input: NoteCreate) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
};

export function NoteList({ notes, disabled = false, onUpdate, onDelete }: NoteListProps) {
  const [editingId, setEditingId] = useState<string | null>(null);

  if (notes.length === 0) {
    return <p className="empty">メモはまだありません。</p>;
  }

  return (
    <ul className="note-list">
      {notes.map((note) => {
        const editing = editingId === note.id;
        return (
          <li key={note.id}>
            {editing ? (
              <NoteForm
                initialTitle={note.title}
                initialBody={note.body}
                submitLabel="保存"
                disabled={disabled}
                onCancel={() => setEditingId(null)}
                onSubmit={async (input) => {
                  await onUpdate(note.id, input);
                  setEditingId(null);
                }}
              />
            ) : (
              <article>
                <header>
                  <h2>{note.title}</h2>
                  <time dateTime={note.created_at}>
                    {new Date(note.created_at).toLocaleString("ja-JP")}
                  </time>
                </header>
                {note.body ? <p>{note.body}</p> : null}
                <div className="form-actions">
                  <button type="button" className="secondary" onClick={() => setEditingId(note.id)}>
                    編集
                  </button>
                  <button
                    type="button"
                    className="danger"
                    disabled={disabled}
                    onClick={() => void onDelete(note.id)}
                  >
                    削除
                  </button>
                </div>
              </article>
            )}
          </li>
        );
      })}
    </ul>
  );
}
