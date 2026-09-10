import api from "./client";

import type {
    InvestigationRequest,
    InvestigationResponse,
} from "../types/investigation";

export async function investigate(
    request: InvestigationRequest,
): Promise<InvestigationResponse> {

    const response =
        await api.post<InvestigationResponse>(
            "/investigations",
            request,
        );

    return response.data;
}