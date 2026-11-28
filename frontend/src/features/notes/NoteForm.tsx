import { useState, type FormEvent } from "react";

import type { NoteCreate } from "../../api/types.ts";

type NoteFormProps = {
  initialTitle?: string;
  initialBody?: string;
  submitLabel: string;
  disabled?: boolean;
  onSubmit: (input: NoteCreate) => Promise<void>;
  onCancel?: () => void;
};

export function NoteForm({
  initialTitle = "",
  initialBody = "",
  submitLabel,
  disabled = false,
  onSubmit,
  onCancel,
}: NoteFormProps) {
  const [title, setTitle] = useState(initialTitle);
  const [body, setBody] = useState(initialBody);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const next = { title: title.trim(), body: body.trim() };
    if (!next.title) {
      return;
    }
    await onSubmit(next);
    if (!onCancel) {
      setTitle("");
      setBody("");
    }
  }

  return (
    <form className="note-form" onSubmit={(event) => void handleSubmit(event)}>
      <label>
        タイトル
        <input
          name="title"
          value={title}
          maxLength={200}
          required
          onChange={(event) => setTitle(event.target.value)}
        />
      </label>
      <label>
        本文
        <textarea
          name="body"
          value={body}
          maxLength={5000}
          rows={4}
          onChange={(event) => setBody(event.target.value)}
        />
      </label>
      <div className="form-actions">
        <button type="submit" disabled={disabled}>
          {submitLabel}
        </button>
        {onCancel ? (
          <button type="button" className="secondary" onClick={onCancel} disabled={disabled}>
            キャンセル
          </button>
        ) : null}
      </div>
    </form>
  );
}
