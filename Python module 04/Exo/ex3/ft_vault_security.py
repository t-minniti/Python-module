def secure_archive(
    filename: str, action: str = "read", content: str = ""
) -> tuple[bool, str]:

    try:
        if action == "read":
            with open(filename, "r") as f:
                return (True, f.read())

        elif action == "write":
            with open(filename, "w") as f:
                f.write(content)
                return (True, "Content successfully written to file")
    except Exception as e:
        return (False, str(e))
    return (False, "Invalid action")


if __name__ == "__main__":
    filename = "secure_archive"
    res = secure_archive("ancient_fragment.txt")
    print("=== Cyber Archives Security ===")

    print(f"\nUsing '{filename}' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "read"))

    print(f"\nUsing '{filename}' to read from a inaccessible file:")
    print(secure_archive("/etc/master.passwd", "read"))

    print(f"\nUsing '{filename}' to read from a regular file:")
    print(secure_archive("ancient_fragment.txt", "read"))

    print(f"\nUsing '{filename}' to write previous content to a new file:")
    if res[0]:
        print(secure_archive("new_file.txt", "write", res[1]))
