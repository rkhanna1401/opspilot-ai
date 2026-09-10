import { Box } from "@mui/material";

export default function TypingCursor() {
    return (
        <Box
            component="span"
            sx={{
                ml: 0.3,
                animation: "blink 1s infinite",
                "@keyframes blink": {
                    "0%": { opacity: 1 },
                    "50%": { opacity: 0 },
                    "100%": { opacity: 1 },
                },
            }}
        >
            █
        </Box>
    );
}