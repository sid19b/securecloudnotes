import React, { useEffect, useState } from "react";
import api from "../services/api";

export default function Notes() {
  const [notes, setNotes] = useState([]);
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");

  async function loadNotes() {
    const res = await api.get("/notes");
    setNotes(res.data);
  }

  async function addNote(e) {
    e.preventDefault();
    const res = await api.post("/notes", { title, body });
    setNotes([res.data, ...notes]);
    setTitle("");
    setBody("");
  }

  async function deleteNote(id) {
    await api.delete(`/notes/${id}`);
    setNotes(notes.filter((n) => n.id !== id));
  }

  useEffect(() => {
    loadNotes();
  }, []);

  return (
    <div>
      <h2>Your Notes</h2>

      <form onSubmit={addNote}>
        <div>Title:</div>
        <input value={title} onChange={(e) => setTitle(e.target.value)} />

        <div>Body:</div>
        <textarea value={body} onChange={(e) => setBody(e.target.value)} />

        <button>Add Note</button>
      </form>

      <hr />

      {notes.map((n) => (
        <div key={n.id}>
          <h3>{n.title}</h3>
          <p>{n.body}</p>
          <button onClick={() => deleteNote(n.id)}>Delete</button>
          <hr />
        </div>
      ))}
    </div>
  );
}
