import { request } from "./client.ts";
import type { Note, NoteCreate, NoteUpdate } from "./types.ts";

export function listNotes(): Promise<Note[]> {
  return request<Note[]>("/api/notes");
}

export function createNote(input: NoteCreate): Promise<Note> {
  return request<Note>("/api/notes", {
    method: "POST",
    body: JSON.stringify(input),
  });
}

export function updateNote(id: string, input: NoteUpdate): Promise<Note> {
  return request<Note>(`/api/notes/${id}`, {
    method: "PATCH",
    body: JSON.stringify(input),
  });
}

export function deleteNote(id: string): Promise<void> {
  return request<void>(`/api/notes/${id}`, { method: "DELETE" });
}
