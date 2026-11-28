/** Mirrors backend `app/schemas/note.py` and the health response. JSON is snake_case. */

export type Health = {
  status: "ok";
};

export type Note = {
  id: string;
  title: string;
  body: string;
  created_at: string;
};

export type NoteCreate = {
  title: string;
  body: string;
};

export type NoteUpdate = {
  title?: string;
  body?: string;
};
