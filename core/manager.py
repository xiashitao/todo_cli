def solve(command, value):
    if command == "list":
        if value == "pedding":
            print("pedding")
        elif value == "done":
            print("done")
        elif value == "all":
            print("all")
    elif command == "done":
        if not value:
            raise ValueError("value must to be support")
        try:
            int_value = int(value)
            print("int_value", int_value)
        except Exception as e:
            raise ValueError(f"value must be int str,{e}")


def manage(args):
    args_dict = vars(args)
    command = args_dict.get("command")
    value = args_dict.get("value")
    solve(command, value)
    # print(vars(args))
    # for key, value in vars(args).items():
    #     print("dictdict", key, value)
