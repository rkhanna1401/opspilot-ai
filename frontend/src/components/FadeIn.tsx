import { motion } from "framer-motion";

interface Props {
    children: React.ReactNode;
}

export default function FadeIn({
    children,
}: Props): React.JSX.Element {

    return (

        <motion.div

            initial={{
                opacity: 0,
                y: 10,
            }}

            animate={{
                opacity: 1,
                y: 0,
            }}

            transition={{
                duration: 0.3,
            }}

        >

            {children}

        </motion.div>

    );

}