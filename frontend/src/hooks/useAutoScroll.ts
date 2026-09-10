import { useEffect } from "react";
import type { RefObject } from "react";

export default function useAutoScroll(
    ref: RefObject<HTMLDivElement | null>,
    deps: unknown[]
) {
    useEffect(() => {
        if (!ref.current) return;

        ref.current.scrollTop =
            ref.current.scrollHeight;
    }, deps);
}