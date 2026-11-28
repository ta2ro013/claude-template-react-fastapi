import { useCallback, useEffect, useState } from "react";

import { createNote, deleteNote, listNotes, updateNote } from "../../api/notes.ts";
import type { Note, NoteCreate, NoteUpdate } from "../../api/types.ts";

function messageFrom(error: unknown, fallback: string): string {
  return error instanceof Error && error.message ? error.message : fallback;
}

export function useNotes() {
  const [notes, setNotes] = useState<Note[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    let cancelled = false;
    listNotes()
      .then((next) => {
        if (!cancelled) {
          setNotes(next);
          setError(null);
        }
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(messageFrom(caught, "メモの取得に失敗しました"));
        }
      })
      .finally(() => {
        if (!cancelled) {
          setLoading(false);
        }
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const runWrite = useCallback(async (action: () => Promise<unknown>, fallback: string) => {
    setSaving(true);
    setError(null);
    try {
      await action();
    } catch (caught) {
      const message = messageFrom(caught, fallback);
      setError(message);
      throw new Error(message);
    } finally {
      setSaving(false);
    }
  }, []);

  const create = useCallback(
    (input: NoteCreate) =>
      runWrite(async () => {
        const created = await createNote(input);
        setNotes((current) => [created, ...current]);
      }, "メモの作成に失敗しました"),
    [runWrite],
  );

  const update = useCallback(
    (id: string, input: NoteUpdate) =>
      runWrite(async () => {
        const updated = await updateNote(id, input);
        setNotes((current) => current.map((note) => (note.id === id ? updated : note)));
      }, "メモの更新に失敗しました"),
    [runWrite],
  );

  const remove = useCallback(
    (id: string) =>
      runWrite(async () => {
        await deleteNote(id);
        setNotes((current) => current.filter((note) => note.id !== id));
      }, "メモの削除に失敗しました"),
    [runWrite],
  );

  return { notes, loading, error, saving, create, update, remove };
}
