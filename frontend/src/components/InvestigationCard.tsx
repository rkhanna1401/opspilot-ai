import {

    Card,

    CardContent,

    Typography,

    List,

    ListItem,

} from "@mui/material";

import StatusChip from "./StatusChip";

import type {
    InvestigationResponse,
} from "../types/investigation";
import FadeIn from "./FadeIn";

interface Props {
    investigation: InvestigationResponse;
}

export default function InvestigationCard({
    investigation,
}: Props){

    return (
    <FadeIn>
        <Card sx={{ mb: 3 }}>

            <CardContent>

                <StatusChip
                    status={investigation.status}
                />

                <Typography
                    variant="h6"
                    sx={{ mt: 2 }}
                >

                    {investigation.title}

                </Typography>

                <Typography
                    sx={{ mt: 2 }}
                >

                    <b>Summary</b>

                </Typography>

                <Typography>

                    {investigation.summary}

                </Typography>

                <Typography
                    sx={{ mt: 3 }}
                >

                    <b>Root Cause</b>

                </Typography>

                <Typography>

                    {investigation.root_cause}

                </Typography>

                <Typography
                    sx={{ mt: 3 }}
                >

                    <b>Recommendations</b>

                </Typography>

                <List>

                    {

                        investigation.recommendations.map(
                            recommendation => (

                                <ListItem
                                    key={recommendation}
                                >

                                    • {recommendation}

                                </ListItem>

                            )
                        )

                    }

                </List>

            </CardContent>

        </Card>
</FadeIn>
    );

}