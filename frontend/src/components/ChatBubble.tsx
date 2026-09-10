import { Box, Paper, Typography } from "@mui/material";
import useTypewriter from "../hooks/useTypewriter";
import TypingCursor from "./TypingCursor";
import FadeIn from "./FadeIn";


interface Props {
    user?: boolean;
    text: string;
}

export default function ChatBubble({
    user = false,
    text,
}: Props): React.JSX.Element {

    // User messages appear instantly.
    // AI messages stream character-by-character.
    const animated = user ? text : useTypewriter(text);

    return (
          <FadeIn>
        <Box
            sx={{
                display: "flex",
                justifyContent: user ? "flex-end" : "flex-start",
                mb: 1.8,
            }}
        >
            <Paper
                sx={{
                    p: 2,
                    maxWidth: "70%",
                    bgcolor: user
                        ? "primary.main"
                        : "background.paper",
                    color: user ? "#fff" : "inherit",
                }}
            >
                <Typography
                    sx={{
                        fontWeight: 700,
                        mb: 0.8,
                    }}
                >
                    {user ? "You" : "OpsPilot"}
                </Typography>

                <Typography sx={{ whiteSpace: "pre-wrap" }}>
                    {animated}

                    {!user && animated.length < text.length && (
                        <TypingCursor />
                    )}
                </Typography>
            </Paper>
        </Box>
           </FadeIn>
    );
  
}