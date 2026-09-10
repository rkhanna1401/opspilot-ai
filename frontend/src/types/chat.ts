import type { InvestigationResponse } from "./investigation";

export type Sender =
    | "user"
    | "assistant";

export interface ChatMessage {

    id: string;

    sender: Sender;

    text: string;

    investigation?: InvestigationResponse;

}