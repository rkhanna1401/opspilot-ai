import { useState } from "react";

import { investigate } from "../api/investigationApi";

import type { ChatMessage } from "../types/chat";

interface Props {
    threadId?: string;
    onThreadCreated?: (id: string) => void;
}

export function useInvestigation({
    threadId,
    onThreadCreated,
}: Props = {}) {
    const [messages, setMessages] = useState<ChatMessage[]>([]);
    const [loading, setLoading] = useState(false);

    /**
     * Clears the current investigation conversation from the UI.
     *
     * This intentionally does not call the backend. A new investigation
     * does not need a backend thread until the user sends a real question.
     */
    function resetInvestigation() {
        setMessages([]);
        setLoading(false);
    }

    async function sendMessage(question: string) {
        if (!question.trim() || loading) {
            return;
        }

        // Add user message immediately.
        setMessages((prev) => [
            ...prev,
            {
                id: crypto.randomUUID(),
                sender: "user",
                text: question,
            },
        ]);

        setLoading(true);

        try {
            const result = await investigate({
                question,
                thread_id: threadId,
            });

            console.log("========== API RESPONSE ==========");
            console.log(result);

            if (!threadId && onThreadCreated && result.thread_id) {
                onThreadCreated(result.thread_id);
            }

            const isRealInvestigation =
                Boolean(result.status) &&
                !["info", "greeting", "acknowledgement"].includes(
                    result.status.toLowerCase(),
                ) &&
                (
                    (result.root_cause?.trim()?.length ?? 0) > 0 ||
                    (result.recommendations?.length ?? 0) > 0
                );

            setMessages((prev) => [
                ...prev,
                {
                    id: crypto.randomUUID(),
                    sender: "assistant",
                    text: result.summary,
                    investigation: isRealInvestigation
                        ? result
                        : undefined,
                },
            ]);
        } catch (error: any) {
            console.error("========== INVESTIGATION ERROR ==========");
            console.error(error);

            if (error.response) {
                console.error("HTTP Status:", error.response.status);
                console.error("Response Body:", error.response.data);
            }

            if (error.request) {
                console.error("Request:", error.request);
            }

            console.error("Message:", error.message);

            setMessages((prev) => [
                ...prev,
                {
                    id: crypto.randomUUID(),
                    sender: "assistant",
                    text:
                        error.response?.data?.detail ??
                        error.message ??
                        "Investigation failed.",
                },
            ]);
        } finally {
            setLoading(false);
        }
    }

    return {
        messages,
        loading,
        sendMessage,
        resetInvestigation,
    };
}
