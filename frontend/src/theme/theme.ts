import { createTheme } from "@mui/material";

export const theme = createTheme({

    palette: {

        mode: "dark",

        primary: {
            main: "#3B82F6"
        },

        background: {
            default: "#0F172A",
            paper: "#1E293B"
        },

        success: {
            main: "#10B981"
        },

        warning: {
            main: "#F59E0B"
        },

        error: {
            main: "#EF4444"
        }

    },

    shape: {
        borderRadius: 12
    },

    typography: {

        fontFamily:
            "'Inter','Segoe UI',sans-serif",

        h4: {
            fontWeight: 700
        },

        h5: {
            fontWeight: 600
        }

    }

});