import React, { useState } from "react";
import api from "../services/api";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const nav = useNavigate();

  async function submit(e) {
    e.preventDefault();
    try {
      const res = await api.post("/login", { email, password });
      localStorage.setItem("token", res.data.access_token);
      nav("/notes");
    } catch (err) {
      alert("Invalid credentials");
    }
  }

  return (
    <div>
      <h2>Login</h2>

      <form onSubmit={submit}>
        <div>Email:</div>
        <input value={email} onChange={(e) => setEmail(e.target.value)} />

        <div>Password:</div>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <button>Login</button>
      </form>
    </div>
  );
}
