import {
    Card,
    CardContent,
    Stack,
    Typography,
    Box,
} from "@mui/material";

import CheckCircleIcon from "@mui/icons-material/CheckCircle";

import SearchIcon from "@mui/icons-material/Search";
import DescriptionIcon from "@mui/icons-material/Description";
import PsychologyIcon from "@mui/icons-material/Psychology";
import AutoAwesomeIcon from "@mui/icons-material/AutoAwesome";

interface Props {
    loading: boolean;
}

const steps = [
    {
        icon: <SearchIcon color="primary" />,
        label: "Searching logs",
    },
    {
        icon: <DescriptionIcon color="primary" />,
        label: "Reading documents",
    },
    {
        icon: <PsychologyIcon color="primary" />,
        label: "Reasoning",
    },
    {
        icon: <AutoAwesomeIcon color="primary" />,
        label: "Generating response",
    },
];

export default function InvestigationTimeline({
    loading,
}: Props): React.JSX.Element {

    if (!loading) return <></>;

    return (
        <Card
            sx={{
                mt: 1.7,
                mb: 1.7,
            }}
        >
            <CardContent>

                <Typography
                    variant="h6"
                    sx={{ mb: 1.7 }}
                >
                    Investigation Progress
                </Typography>

                <Stack spacing={1.7}>

                    {steps.map((step, index) => (

                        <Box
                            key={index}
                            sx={{
                                display: "flex",
                                alignItems: "center",
                                gap: 1.7,
                            }}
                        >

                            {loading
                                ? step.icon
                                : <CheckCircleIcon color="success" />
                            }

                            <Typography>

                                {step.label}

                            </Typography>

                        </Box>

                    ))}

                </Stack>

            </CardContent>

        </Card>
    );
}