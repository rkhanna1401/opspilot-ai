import {
  Box,
  Typography,
  Paper,
  Stack,
} from "@mui/material";

import SmartToyIcon from "@mui/icons-material/SmartToy";

const suggestions = [
  "Why is nginx deployment failing?",
  "Explain CrashLoopBackOff",
  "Show kubectl debugging commands",
];

export default function EmptyState() {
  return (
    <Paper
      elevation={0}
      sx={{
        flex: 1,
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        bgcolor: "transparent",
      }}
    >
      <Box
    sx={{
        textAlign: "center",
    }}
>

        <SmartToyIcon
          sx={{
            fontSize: 80,
            color: "#3b82f6",
            mb: 2,
          }}
        />

        <Typography
          variant="h3"
          sx={{
            fontWeight: 700,
            mb: 2,
          }}
        >
          OpsPilot AI
        </Typography>

        <Typography
          color="text.secondary"
          sx={{ mb: 5 }}
        >
          AI Powered Kubernetes Investigation Assistant
        </Typography>

        <Typography
          variant="h6"
          sx={{ mb: 2 }}
        >
          Try asking
        </Typography>

        <Stack spacing={2}>

          {suggestions.map((item) => (
            <Paper
              key={item}
              elevation={0}
              sx={{
                p: 2,
                cursor: "pointer",
                bgcolor: "#1e293b",
                transition: ".2s",

                "&:hover": {
                  bgcolor: "#334155",
                },
              }}
            >
              <Typography>{item}</Typography>
            </Paper>
          ))}

        </Stack>
      </Box>
    </Paper>
  );
}