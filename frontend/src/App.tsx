import { Alert, Button, Chip, Container, LinearProgress, Paper, Stack, TextField, Typography } from "@mui/material";
import { useState } from "react";
import { type AgentEvent, investigate } from "./api";
import ReportCard from "./ReportCard";

const EXAMPLES = [
  "Why is storefront not starting?",
  "Why does payments-api keep restarting?",
  "What is wrong with report-worker?",
];

export default function App() {
  const [question, setQuestion] = useState("");
  const [events, setEvents] = useState<AgentEvent[]>([]);
  const [busy, setBusy] = useState(false);

  async function ask(text: string) {
    if (!text.trim() || busy) return;
    setQuestion(text);
    setEvents([]);
    setBusy(true);
    const add = (event: AgentEvent) => setEvents((previous) => [...previous, event]);
    try {
      await investigate(text, add);
    } catch (error) {
      add({ type: "error", text: error instanceof Error ? error.message : "The request failed." });
    } finally {
      setBusy(false);
    }
  }

  const steps = events.filter((event) => event.type === "step");

  return (
    <Container component="main" maxWidth="md" sx={{ py: 5 }}>
      <Stack spacing={3}>
        <div>
          <Typography component="h1" variant="h4" sx={{ fontWeight: 700 }}>
            OpsPilot AI
          </Typography>
          <Typography color="text.secondary">
            Ask why a deployment is failing. The answer comes with evidence from the cluster.
          </Typography>
        </div>

        <Stack
          component="form"
          direction="row"
          spacing={1}
          onSubmit={(event) => {
            event.preventDefault();
            void ask(question);
          }}
        >
          <TextField
            fullWidth
            label="Your question"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            slotProps={{ htmlInput: { maxLength: 1000 } }}
          />
          <Button type="submit" variant="contained" disabled={busy || !question.trim()}>
            Investigate
          </Button>
        </Stack>

        <Stack direction="row" useFlexGap spacing={1} sx={{ flexWrap: "wrap" }}>
          {EXAMPLES.map((example) => (
            <Chip key={example} label={example} disabled={busy} onClick={() => void ask(example)} />
          ))}
        </Stack>

        {(busy || steps.length > 0) && (
          <Paper sx={{ p: 2 }} aria-live="polite">
            <Typography component="h2" variant="subtitle2" color="text.secondary" gutterBottom>
              What the agent looked at
            </Typography>
            {steps.map((step, index) => (
              <Typography key={index} sx={{ fontFamily: "Consolas, monospace", fontSize: 14 }}>
                {index + 1}. {step.tool}({Object.values(step.args).join(", ")})
              </Typography>
            ))}
            {busy && <LinearProgress sx={{ mt: 1.5 }} />}
          </Paper>
        )}

        {events.map((event, index) => {
          if (event.type === "report") return <ReportCard key={index} report={event.report} />;
          if (event.type === "answer") return <Alert key={index} severity="info">{event.text}</Alert>;
          if (event.type === "error") return <Alert key={index} severity="error">{event.text}</Alert>;
          return null;
        })}
      </Stack>
    </Container>
  );
}
