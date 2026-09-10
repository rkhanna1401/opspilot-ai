import Chip from "@mui/material/Chip";

interface Props {
  status: string;
}

export default function StatusChip({ status }: Props) {
  let color:
    | "default"
    | "primary"
    | "secondary"
    | "error"
    | "info"
    | "success"
    | "warning" = "success";

  if (status === "Critical") {
    color = "error";
  } else if (status === "Warning") {
    color = "warning";
  }

  return (
    <Chip
      label={status}
      color={color}
      variant="filled"
      size="small"
    />
  );
}