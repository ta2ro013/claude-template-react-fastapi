import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";

import type { Note } from "../../api/types.ts";
import { NotesPage } from "./NotesPage.tsx";

vi.mock("../../api/notes.ts", () => ({
  listNotes: vi.fn(),
  createNote: vi.fn(),
  updateNote: vi.fn(),
  deleteNote: vi.fn(),
}));

import { createNote, deleteNote, listNotes } from "../../api/notes.ts";

const sample: Note = {
  id: "1",
  title: "買い物",
  body: "牛乳",
  created_at: "2026-01-02T00:00:00Z",
};

beforeEach(() => {
  vi.mocked(listNotes).mockReset();
  vi.mocked(createNote).mockReset();
  vi.mocked(deleteNote).mockReset();
});

describe("NotesPage", () => {
  it("shows an empty state", async () => {
    // --------
    // Arrange
    // --------
    vi.mocked(listNotes).mockResolvedValue([]);

    // --------
    // Act
    // --------
    render(<NotesPage />);

    // --------
    // Assert
    // --------
    expect(await screen.findByText("メモはまだありません。")).toBeInTheDocument();
  });

  it("creates a note from the form and shows it", async () => {
    // --------
    // Arrange
    // --------
    vi.mocked(listNotes).mockResolvedValue([]);
    vi.mocked(createNote).mockImplementation(async (input) => ({ ...sample, ...input }));
    const user = userEvent.setup();
    render(<NotesPage />);
    await screen.findByText("メモはまだありません。");

    // --------
    // Act
    // --------
    await user.type(screen.getByLabelText("タイトル"), "買い物");
    await user.type(screen.getByLabelText("本文"), "牛乳");
    await user.click(screen.getByRole("button", { name: "追加" }));

    // --------
    // Assert
    // --------
    expect(await screen.findByRole("heading", { name: "買い物" })).toBeInTheDocument();
  });

  it("deletes a note", async () => {
    // --------
    // Arrange
    // --------
    vi.mocked(listNotes).mockResolvedValue([sample]);
    vi.mocked(deleteNote).mockResolvedValue(undefined);
    const user = userEvent.setup();
    render(<NotesPage />);

    // --------
    // Act
    // --------
    await user.click(await screen.findByRole("button", { name: "削除" }));

    // --------
    // Assert
    // --------
    expect(await screen.findByText("メモはまだありません。")).toBeInTheDocument();
  });
});
