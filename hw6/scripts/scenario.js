import http from "k6/http";
import { check, group } from "k6";

const BASE = "http://localhost:3333";

// Целевые SLO из задания
export const options = {
  scenarios: {
    // Чтение выполняется чаще записи
    read: {
      executor: "constant-arrival-rate",
      exec: "readFlow",
      rate: 40, // 40 RPS на чтение
      duration: "30s",
      preAllocatedVUs: 20,
      maxVUs: 60,
    },
    write: {
      executor: "constant-arrival-rate",
      exec: "writeFlow",
      rate: 15, // 15 RPS на запись
      duration: "30s",
      preAllocatedVUs: 20,
      maxVUs: 60,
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

// Корреляция №1: регистрация пользователя и логин -> токен.
// Выполняется один раз до VU. Возвращаем токен и набор тестовых пользователей.
export function setup() {
  const users = [];
  const N = 30; // пул пользователей для сценария записи
  for (let i = 0; i < N; i++) {
    const username = `load_${Date.now()}_${i}`;
    const password = "secret123";
    http.post(`${BASE}/api/users`, JSON.stringify({ username, password }), {
      headers: { "Content-Type": "application/json" },
    });
    const login = http.post(
      `${BASE}/api/users/token/login`,
      JSON.stringify({ username, password }),
      { headers: { "Content-Type": "application/json" } }
    );
    users.push(login.json("token"));
  }
  return { tokens: users };
}

// Чтение: quotes и ratings (используем один общий токен из пула)
export function readFlow(data) {
  const token = data.tokens[0];

  group("GET /api/quotes", function () {
    const res = http.get(`${BASE}/api/quotes`);
    check(res, {
      "quotes status 200": (r) => r.status === 200,
      "quotes has non-empty array": (r) => r.json().quotes.length > 0,
    });
  });

  group("GET /api/ratings", function () {
    const res = http.get(`${BASE}/api/ratings`, { headers: authHeaders(token) });
    check(res, {
      "ratings status 200": (r) => r.status === 200,
      "ratings body has ratings": (r) => typeof r.json().ratings === "object",
    });
  });
}

// Запись: генерация пиццы + оценка
export function writeFlow(data) {
  // берём токен из пула (каждый VU свой)
  const token = data.tokens[__VU % data.tokens.length];

  // Корреляция №2: генерация пиццы, извлекаем pizza.id
  const pizzaParams = {
    maxCaloriesPerSlice: Math.floor(Math.random() * (1200 - 400 + 1)) + 400, // 400-1200
    mustBeVegetarian: Math.random() < 0.5,
    minNumberOfToppings: 2,
    maxNumberOfToppings: Math.floor(Math.random() * (6 - 2 + 1)) + 2, // 2-6
  };
  const pizzaRes = http.post(`${BASE}/api/pizza`, JSON.stringify(pizzaParams), {
    headers: authHeaders(token),
  });
  const pizzaId = pizzaRes.json("pizza.id");

  check(pizzaRes, {
    "pizza status 200": (r) => r.status === 200,
    "pizza has id": (r) => r.json("pizza.id") !== undefined,
  });

  // Оценка полученной пиццы
  const ratingRes = http.post(
    `${BASE}/api/ratings`,
    JSON.stringify({ pizza_id: pizzaId, stars: Math.floor(Math.random() * 5) + 1 }), // 1-5
    { headers: authHeaders(token) }
  );

  check(ratingRes, {
    "rating status 201": (r) => r.status === 201,
    "rating body has stars": (r) => r.json("stars") !== undefined,
  });
}