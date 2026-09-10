import { Box } from "@mui/material";
import { useRef, useState } from "react";

import Header from "../components/Header";
import Sidebar from "../components/Sidebar";
import ChatBubble from "../components/ChatBubble";
import ChatInput from "../components/ChatInput";
import InvestigationCard from "../components/InvestigationCard";
import EmptyState from "../components/EmptyState";
import Footer from "../components/Footer";
import InvestigationTimeline from "../components/InvestigationTimeline";
import useAutoScroll from "../hooks/useAutoScroll";
import { useConversation } from "../hooks/useConversation";
import { useInvestigation } from "../hooks/useInvestigation";

export default function ChatPage() {
    const {
        history,
        threadId,
        setThreadId,
        startNewConversation,
    } = useConversation();

    const {
        messages,
        loading,
        sendMessage,
        resetInvestigation,
    } = useInvestigation({
        threadId,
        onThreadCreated: setThreadId,
    });

    // Forces ChatInput to remount so its local text state is also cleared.
    const [inputResetKey, setInputResetKey] = useState(0);

    const scrollRef = useRef<HTMLDivElement>(null);

    useAutoScroll(scrollRef, [messages, loading]);

    function handleNewInvestigation() {
        if (loading) {
            return;
        }

        // Start a fresh frontend investigation context.
        startNewConversation();
        resetInvestigation();

        // Clear any text currently sitting in the input.
        setInputResetKey((prev) => prev + 1);
    }

    return (
        <Box
            sx={{
                display: "flex",
                height: "100vh",
            }}
        >
            <Sidebar
                conversations={history}
                selected={threadId}
                onSelect={setThreadId}
                onNew={handleNewInvestigation}
            />

            <Box
                sx={{
                    flex: 1,
                    display: "flex",
                    flexDirection: "column",
                }}
            >
                <Header />

                <Box
                    ref={scrollRef}
                    sx={{
                        flex: 1,
                        overflowY: "auto",
                        p: 3,
                    }}
                >
                    {messages.length === 0 ? (
                        <EmptyState />
                    ) : (
                        <>
                            {messages.map((message) => (
                                <Box key={message.id} sx={{ mb: 2.5 }}>
                                    {message.sender === "user" ? (
                                        <ChatBubble
                                            user
                                            text={message.text}
                                        />
                                    ) : (
                                        <>
                                            <ChatBubble
                                                text={message.text}
                                            />

                                            {/* Only show the investigation card for real investigations. */}
                                            {message.investigation &&
                                                message.investigation.root_cause !==
                                                    "No investigation required." && (
                                                    <InvestigationCard
                                                        investigation={
                                                            message.investigation
                                                        }
                                                    />
                                                )}
                                        </>
                                    )}
                                </Box>
                            ))}

                            {loading && (
                                <InvestigationTimeline loading={loading} />
                            )}
                        </>
                    )}
                </Box>

                <Box sx={{ p: 2 }}>
                    <ChatInput
                        key={inputResetKey}
                        loading={loading}
                        onSend={sendMessage}
                    />
                </Box>

                <Footer />
            </Box>
        </Box>
    );
}
