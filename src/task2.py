import os
import random
import signal
import time


children = []

count = 10

for i in range(count):

    pid = os.fork()

    if pid == 0:

        number = random.random()

        print(f"Child {os.getpid()} -> {number}")

        if number >= 0.5:
            print("Successful finish")
            os._exit(0)

        while True:
            time.sleep(1)

    else:
        children.append(pid)


time.sleep(3)

print("\nFinished processes:\n")

for pid in children[:]:

    result = os.waitpid(pid, os.WNOHANG)

    if result[0] != 0:

        print(f"{pid} finished")

        children.remove(pid)


print("\nRunning processes:\n")

for pid in children:
    print(pid)


time.sleep(5)

print("\nKilling running processes...\n")

for pid in children:

    os.kill(pid, signal.SIGTERM)

    finished_pid, status = os.waitpid(pid, 0)

    if os.WIFSIGNALED(status):

        sig = os.WTERMSIG(status)

        print(f"{finished_pid} terminated by signal {sig}")
