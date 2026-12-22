import http from "k6/http";
import { check, group, sleep } from "k6";

const BASE = "http://localhost:3333";

export const options = {
  scenarios: {
    read: {
      executor: "ramping-vus",
      exec: "readFlow",
      // 5 ступеней по 30 сек, добавляем по 200 VU
      startVUs: 50,
      stages: [
        { target: 50, duration: "30s" },   // заведомо в SLO
        { target: 250, duration: "30s" },  // ступень 2
        { target: 500, duration: "30s" },  // ступень 3
        { target: 750, duration: "30s" },  // ступень 4
        { target: 1000, duration: "30s" }, // ступень 5 — за пределом
      ],
    },
  },
  thresholds: {
    http_req_duration: ["p(95)<150", "p(99)<300"],
    http_req_failed: ["rate<0.01"],
    checks: ["rate>0.99"],
  },
};

function authHeaders(token) {
  return {
    "Content-Type": "application/json",
    Authorization: `Token ${token}`,
  };
}

export function setup() {
  const username = `cap_${Date.now()}`;
  const password = "secret123";
  http.post(`${BASE}/api/users`, JSON.stringify({ username, password }), {
    headers: { "Content-Type": "application/json" },
  });
  const login = http.post(
    `${BASE}/api/users/token/login`,
    JSON.stringify({ username, password }),
    { headers: { "Content-Type": "application/json" } }
  );
  return { token: login.json("token") };
}

export function readFlow(data) {
  // читаем quotes и ratings, с небольшой паузой как реальный пользователь
  group("GET /api/quotes", function () {
    const res = http.get(`${BASE}/api/quotes`);
    check(res, {
      "quotes status 200": (r) => r.status === 200,
      "quotes has non-empty array": (r) => r.json().quotes.length > 0,
    });
  });

  group("GET /api/ratings", function () {
    const res = http.get(`${BASE}/api/ratings`, { headers: authHeaders(data.token) });
    check(res, {
      "ratings status 200": (r) => r.status === 200,
      "ratings body has ratings": (r) => typeof r.json().ratings === "object",
    });
  });
  
  // 50мс между итерациями
  sleep(0.05); 
}