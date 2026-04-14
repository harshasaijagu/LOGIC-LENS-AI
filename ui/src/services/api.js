const API_BASE_URL = "http://localhost:8000";

async function request(path, payload) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }

  return response.json();
}

export function generateFlow(code) {
  return request("/flow", { code });
}

export function askChat(payload) {
  return request("/chat", payload);
}
