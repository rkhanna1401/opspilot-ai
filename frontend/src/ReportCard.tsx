import { Box, Chip, Paper, Stack, Typography } from "@mui/material";
import type { ReactNode } from "react";
import type { Report } from "./api";

const CATEGORY_LABELS: Record<string, string> = {
  image_pull: "Image pull failure",
  crash_loop: "Crash loop",
  out_of_memory: "Out of memory",
  scheduling: "Cannot be scheduled",
  failing_probe: "Failing probe",
  healthy: "Healthy",
  unknown: "Cause not established",
};

function categoryColor(category: string) {
  if (category === "healthy") return "success";
  return category === "unknown" ? "warning" : "error";
}

function Section({ title, children }: { title: string; children: ReactNode }) {
  return (
    <Box component="section">
      <Typography component="h3" variant="subtitle2" color="text.secondary" gutterBottom>
        {title}
      </Typography>
      {children}
    </Box>
  );
}

export default function ReportCard({ report }: { report: Report }) {
  return (
    <Paper sx={{ p: 3 }}>
      <Stack spacing={2.5}>
        <Stack direction="row" spacing={1}>
          <Chip
            size="small"
            color={categoryColor(report.category)}
            label={CATEGORY_LABELS[report.category] ?? report.category}
          />
          <Chip size="small" variant="outlined" label={`Confidence: ${report.confidence}`} />
        </Stack>
        <Typography component="h2" variant="h6">
          {report.summary}
        </Typography>
        <Section title="Root cause">
          <Typography>{report.root_cause}</Typography>
        </Section>
        <Section title="Evidence, found word for word in the cluster's answers">
          {report.evidence.length === 0 && <Typography>None. Treat this answer as a guess.</Typography>}
          <Stack spacing={1}>
            {report.evidence.map(({ source, quote }) => (
              <Box key={source + quote} sx={{ borderLeft: 3, borderColor: "primary.main", pl: 1.5 }}>
                <Typography sx={{ fontFamily: "Consolas, monospace", fontSize: 14, overflowWrap: "anywhere" }}>
                  {quote}
                </Typography>
                <Typography variant="caption" color="text.secondary">
                  {source}
                </Typography>
              </Box>
            ))}
          </Stack>
        </Section>
        {report.next_steps.length > 0 && (
          <Section title="Next steps">
            <Box component="ol" sx={{ m: 0, pl: 3, overflowWrap: "anywhere" }}>
              {report.next_steps.map((step) => (
                <li key={step}>{step}</li>
              ))}
            </Box>
          </Section>
        )}
        {report.runbooks.length > 0 && (
          <Section title="Runbooks used">
            <Typography>{report.runbooks.join(", ")}</Typography>
          </Section>
        )}
      </Stack>
    </Paper>
  );
}
