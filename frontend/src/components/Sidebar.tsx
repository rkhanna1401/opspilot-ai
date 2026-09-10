import {
  Box,
  Button,
  Divider,
  List,
  ListItemButton,
  ListItemText,
  Typography,
} from "@mui/material";
import AddIcon from "@mui/icons-material/Add";

interface Props {
  conversations: string[];
  selected?: string;
  onSelect: (id: string) => void;
  onNew: () => void;
}

export default function Sidebar({
  conversations,
  selected,
  onSelect,
  onNew,
}: Props) {
  return (
    <Box
      sx={{
        width: 280,
        height: "100vh",
        bgcolor: "#111827",
        color: "white",
        display: "flex",
        flexDirection: "column",
      }}
    >
      <Box sx={{ p: 2 }}>
        <Button
          fullWidth
          variant="contained"
          startIcon={<AddIcon />}
          onClick={onNew}
          sx={{
            textTransform: "uppercase",
            fontWeight: 700,
          }}
        >
          New Investigation
        </Button>
      </Box>

      <Divider />

      <Typography
        sx={{
          px: 2,
          py: 1,
          color: "#9ca3af",
          fontWeight: 700,
        }}
      >
        Conversations
      </Typography>

      <List sx={{ flex: 1 }}>
        {conversations.map((id) => (
          <ListItemButton
            key={id}
            selected={selected === id}
            onClick={() => onSelect(id)}
          >
            <ListItemText
              primary={`Investigation ${id.substring(0, 8)}`}
            />
          </ListItemButton>
        ))}
      </List>
    </Box>
  );
}
