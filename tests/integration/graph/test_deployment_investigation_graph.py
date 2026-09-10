from uuid import uuid4

from app.bootstrap.application import build_graph


def main():
    graph = build_graph()

    answer = graph.invoke(
        question="Why is nginx deployment failing?",
        thread_id=str(uuid4()),
    )

    print(answer)
    


if __name__ == "__main__":
    main()