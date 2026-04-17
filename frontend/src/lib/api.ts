/**
 * Axios-based API client for communicating with the FastAPI backend.
 * Handles auth token injection, error formatting, and typed API calls.
 */

import axios, { AxiosError } from "axios";
import type {
  TokenResponse,
  LoginPayload,
  RegisterPayload,
  KundaliInput,
  KundaliResponse,
  KundaliListItem,
  User,
  MatchmakingResponse,
} from "@/types";

// ── Axios instance ──────────────────────────────────────────
const api = axios.create({
  baseURL: "/api",
  headers: { "Content-Type": "application/json" },
  timeout: 30000,
});

// ── Request interceptor: inject Bearer token ────────────────
api.interceptors.request.use((config) => {
  if (typeof window !== "undefined") {
    const token = localStorage.getItem("access_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
  }
  return config;
});

// ── Response interceptor: handle errors ─────────────────────
api.interceptors.response.use(
  (response) => response,
  (error: AxiosError<{ detail?: string }>) => {
    // Auto-logout on 401
    if (error.response?.status === 401 && typeof window !== "undefined") {
      localStorage.removeItem("access_token");
      // Don't redirect if already on login/register page
      if (!window.location.pathname.includes("/login") && !window.location.pathname.includes("/register")) {
        window.location.href = "/login";
      }
    }
    const message = error.response?.data?.detail || error.message || "An error occurred";
    return Promise.reject(new Error(message));
  }
);

// ══════════════════════════════════════════════════════════════
//  AUTH API
// ══════════════════════════════════════════════════════════════

export async function registerUser(data: RegisterPayload): Promise<TokenResponse> {
  const res = await api.post<TokenResponse>("/auth/register", data);
  return res.data;
}

export async function loginUser(data: LoginPayload): Promise<TokenResponse> {
  const res = await api.post<TokenResponse>("/auth/login", data);
  return res.data;
}

export async function getProfile(): Promise<User> {
  const res = await api.get<User>("/auth/me");
  return res.data;
}

// ══════════════════════════════════════════════════════════════
//  KUNDALI API
// ══════════════════════════════════════════════════════════════

export async function generateKundali(data: KundaliInput): Promise<KundaliResponse> {
  const res = await api.post<KundaliResponse>("/kundali/generate", data);
  return res.data;
}

export async function getKundaliHistory(): Promise<KundaliListItem[]> {
  const res = await api.get<KundaliListItem[]>("/kundali/history");
  return res.data;
}

export async function getKundaliById(id: string): Promise<KundaliResponse> {
  const res = await api.get<KundaliResponse>(`/kundali/${id}`);
  return res.data;
}

export async function performMatchmaking(
  brideId: string,
  groomId: string
): Promise<MatchmakingResponse> {
  const res = await api.post<MatchmakingResponse>("/kundali/matchmaking", {
    bride_kundali_id: brideId,
    groom_kundali_id: groomId,
  });
  return res.data;
}

export default api;
