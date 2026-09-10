import { useEffect, useState } from "react";

export default function useTypewriter(
    text: string,
    speed = 12
) {
    const [displayed, setDisplayed] = useState("");

    useEffect(() => {
        setDisplayed("");

        let index = 0;

        const timer = setInterval(() => {
            index++;

            setDisplayed(text.slice(0, index));

            if (index >= text.length) {
                clearInterval(timer);
            }
        }, speed);

        return () => clearInterval(timer);
    }, [text, speed]);

    return displayed;
}