import argparse


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='iAgent')
    parser.add_argument('--dataset', type=str, default="amazon", help='type of dataset')
    parser.add_argument('--domain', type=str, default="books", help='type of dataset')
    parser.add_argument('--agent_type', type=str, default="static", help='type of runagent')

    args = parser.parse_args()

    from i2agent.main_iagent_mp import run

    run(args)
