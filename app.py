from agent_graph import run_agent

while True:
    q = input("\nAsk: ")
    if q.lower() == "exit":
        break

    res = run_agent(q)

    print("\nAnswer:\n", res["answer"])

    if res.get("code"):
        print("\nCode:\n", res["code"])

    if res.get("execution_output"):
        print("\nExecution Output:\n", res["execution_output"])

    if res.get("sources"):
        print("\nSources:")
        for s in res["sources"]:
            print("-", s)