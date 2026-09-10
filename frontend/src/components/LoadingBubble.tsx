import { Paper, Typography } from "@mui/material";

export default function LoadingBubble() {
  return (
    <Paper
      sx={{
        p: 2,
        width: 300,
        bgcolor: "#f5f5f5",
      }}
    >
      <Typography
    sx={{
        fontWeight: 700,
    }}
>
        🔍 Investigating...
      </Typography>

      <Typography variant="body2">
        Searching documents...
      </Typography>

      <Typography variant="body2">
        Inspecting Kubernetes...
      </Typography>

      <Typography variant="body2">
        Generating RCA...
      </Typography>
    </Paper>
  );
}