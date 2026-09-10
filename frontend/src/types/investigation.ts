export interface InvestigationRequest {
    question: string;
    thread_id?: string;
}

export interface InvestigationResponse {

    request_id: string;

    thread_id: string;

    timestamp: string;

    title: string;

    status: string;

    summary: string;

    root_cause: string;

    recommendations: string[];

}