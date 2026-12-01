// =========================
// src/services/authService.js
// =========================

import { API_URL } from "../api/config";

const API = API_URL;

/* =======================
   REGISTRO DE USUARIOS
======================= */
export async function registerUser(userData) {
  const res = await fetch(`${API}/api/usuarios`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      nombre: userData.nombre,
      email: userData.email,
      password: userData.contrasena,
    }),
  });

  const data = await res.json();
  if (!res.ok) throw new Error(data.mensaje || "Error en el registro");
  return data;
}

/* =======================
   LOGIN DE USUARIOS
======================= */
export async function login(email, password) {
  const res = await fetch(`${API}/api/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });

  const data = await res.json();
  if (!res.ok) throw new Error(data.mensaje || "Error en el login");

  // Guardamos el token en localStorage
  saveSession(data.token);
  return data;
}

/* =======================
   SESIÓN Y TOKEN
======================= */
export function saveSession(token) {
  if (token) localStorage.setItem("token", token);
}

export function logout() {
  localStorage.removeItem("token");
}

export function getToken() {
  return localStorage.getItem("token");
}

export function handleExpiredToken(errorMessage) {
  if (errorMessage && errorMessage.toLowerCase().includes("token expirado")) {
    localStorage.removeItem("token");
    window.location.reload();
  }
}

export function getUserFromToken() {
  const token = getToken();
  if (!token) return null;
  try {
    const decoded = JSON.parse(atob(token.split(".")[1]));
    return decoded;
  } catch {
    return null;
  }
}

/* =======================
   PETICIONES AUTENTICADAS
======================= */
// 🔒 Nueva función: fetch con token automático
export async function fetchWithAuth(endpoint, options = {}) {
  const token = getToken();
  const headers = {
    "Content-Type": "application/json",
    ...(options.headers || {}),
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };

  const res = await fetch(`${API}${endpoint}`, { ...options, headers });

  // Si hay token expirado o error 401
  if (res.status === 401) {
    handleExpiredToken("token expirado");
    throw new Error("Token expirado o inválido");
  }

  const data = await res.json();
  if (!res.ok) throw new Error(data.mensaje || "Error al procesar la solicitud");
  return data;
}
