import React, { useState } from "react";
import api from "../services/api";
import { useNavigate } from "react-router-dom";

export default function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const nav = useNavigate();

  async function submit(e) {
    e.preventDefault();
    try {
      await api.post("/register", { email, password });
      alert("Registered successfully!");
      nav("/login");
    } catch (err) {
      alert(err.response?.data?.error || "Registration failed");
    }
  }

  return (
    <div>
      <h2>Register</h2>

      <form onSubmit={submit}>
        <div>Email:</div>
        <input value={email} onChange={(e) => setEmail(e.target.value)} />

        <div>Password:</div>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <button>Register</button>
      </form>
    </div>
  );
}
