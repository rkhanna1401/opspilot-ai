import {
  AppBar,
  Toolbar,
  Typography,
  Box,
  Chip,
} from "@mui/material";

import SmartToyIcon from "@mui/icons-material/SmartToy";

export default function Header() {
  return (
    <AppBar
      position="static"
      elevation={0}
      sx={{
        bgcolor: "#1e293b",
        borderBottom: "1px solid #334155",
      }}
    >
      <Toolbar>
        <SmartToyIcon sx={{ mr: 2 }} />

        <Typography
          variant="h6"
          sx={{ fontWeight: 700 }}
        >
          OpsPilot AI
        </Typography>

        <Box sx={{ flexGrow: 1 }} />

        <Chip
          label="LangGraph + RAG"
          color="primary"
          size="small"
          sx={{ mr: 1 }}
        />

        <Chip
          label="Kubernetes"
          color="success"
          size="small"
        />
      </Toolbar>
    </AppBar>
  );
}