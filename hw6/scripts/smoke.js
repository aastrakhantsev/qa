import http from "k6/http";
import { check } from "k6";

export const options = {
  vus: 5,
  duration: "15s",
};

// Smoke-тест: один GET /api/quotes, проверка 200 и непустого JSON.
export default function () {
  const res = http.get("http://localhost:3333/api/quotes");

  check(res, {
    "GET /api/quotes status is 200": (r) => r.status === 200,
    "GET /api/quotes body is valid JSON with quotes": (r) => {
      try {
        const body = r.json();
        return Array.isArray(body.quotes) && body.quotes.length > 0;
      } catch (e) {
        return false;
      }
    },
  });
}