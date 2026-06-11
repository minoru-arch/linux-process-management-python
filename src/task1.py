import os


def my_system(command):
    pid = os.fork()

    if pid == 0:
        os.execl("/bin/sh", "sh", "-c", command)
    else:
        _, status = os.wait()

        return os.WEXITSTATUS(status)


result = my_system("ls")

print("Exit code:", result)
