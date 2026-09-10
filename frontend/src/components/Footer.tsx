import { Box, Typography } from "@mui/material";

export default function Footer() {
  return (
    <Box
      sx={{
        textAlign: "center",
        py: 1,
        borderTop: "1px solid #334155",
        color: "#94a3b8",
        fontSize: 13,
      }}
    >
      <Typography variant="caption">
        OpsPilot AI • LangGraph • FastAPI • React • Qdrant
      </Typography>
    </Box>
  );
}