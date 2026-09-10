import { useState } from "react";

export function useConversation() {
  const [threadId, setThreadId] = useState<string>();
  const [history, setHistory] = useState<string[]>([]);

  function startNewConversation() {
    setThreadId(undefined);
  }

  function addConversation(id: string) {
    if (!history.includes(id)) {
      setHistory((prev) => [id, ...prev]);
    }

    setThreadId(id);
  }

  return {
    threadId,
    history,
    addConversation,
    startNewConversation,
    setThreadId,
  };
}