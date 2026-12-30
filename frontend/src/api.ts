export interface Report {
  category: string;
  summary: string;
  root_cause: string;
  evidence: { source: string; quote: string }[];
  runbooks: string[];
  next_steps: string[];
  confidence: "high" | "medium" | "low";
}

export type AgentEvent =
  | { type: "step"; tool: string; args: Record<string, string> }
  | { type: "report"; report: Report }
  | { type: "answer" | "error"; text: string };

/** Sends the question and calls `onEvent` for each JSON line as the agent works. */
export async function investigate(question: string, onEvent: (event: AgentEvent) => void) {
  const response = await fetch("/api/investigations", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });
  if (!response.ok || !response.body) {
    throw new Error(`The API answered ${response.status}. Is it running on port 8009?`);
  }

  const reader = response.body.pipeThrough(new TextDecoderStream()).getReader();
  let buffer = "";
  for (;;) {
    const { done, value } = await reader.read();
    if (done) return;
    buffer += value;
    const lines = buffer.split("\n");
    buffer = lines.pop() ?? "";
    lines.forEach((line) => onEvent(JSON.parse(line)));
  }
}
