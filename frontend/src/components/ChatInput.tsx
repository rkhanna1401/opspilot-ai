import { useState } from "react";

import {
  Box,
  IconButton,
  Paper,
  TextField,
} from "@mui/material";

import SendIcon from "@mui/icons-material/Send";

interface Props {
  loading: boolean;
  onSend: (text: string) => void;
}

export default function ChatInput({
  loading,
  onSend,
}: Props) {
  const [text, setText] = useState("");

  function submit() {
    if (!text.trim()) return;

    onSend(text.trim());
    setText("");
  }

  return (
    <Paper
      elevation={0}
      sx={{
        p: 1.7,
        borderTop: "1px solid #334155",
        bgcolor: "#1e293b",
      }}
    >
      <Box
    sx={{
        display: "flex",
        alignItems: "flex-end",
        gap: 1.7,
    }}
>
        <TextField
          fullWidth
          multiline
          minRows={1}
          maxRows={6}
          placeholder="Ask anything about your Kubernetes cluster..."
          value={text}
          disabled={loading}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => {
            if (
              e.key === "Enter" &&
              !e.shiftKey
            ) {
              e.preventDefault();
              submit();
            }
          }}
        />

        <IconButton
          color="primary"
          onClick={submit}
          disabled={loading}
        >
          <SendIcon />
        </IconButton>
      </Box>
    </Paper>
  );
}