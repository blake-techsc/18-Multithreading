"""
multithreading - allows for running multiple processes at the same time

useful wutg I/O tasks
- reading and writing files
- waiting for user input
- fetching data from an api or website
"""

# import time to simulate delays
# import threading to make multiple threads
import time
import threading
import datetime

def walk_dog():
    time.sleep(8)
    print("You walked the dog")

def walk_dog_args(name):
    time.sleep(8)
    print("You walked the dog. His name is " + name)

def take_out_trash():
    time.sleep(2)
    print("You took out the trash")

def get_mail():
    time.sleep(4)
    print("You got the mail")

def main():
    # doesnt use threading
    start = datetime.datetime.now
    walk_dog()
    take_out_trash()
    get_mail()
    end = datetime.datetime.now()
    timetaken = end - start
    print(timetaken)

def main_threading():
    start = datetime.datetime.now
    chore1 = threading.Thread(target=walk_dog)
    chore2 = threading.Thread(target=take_out_trash)
    chore3 = threading.Thread(target=get_mail)

    chore1.start()
    chore2.start()
    chore3.start()
    chore1.join()
    chore2.join()
    chore3.join()

    end = datetime.datetime.now()
    timetaken = end - start
    print(timetaken)


def main_threading_arguments():
    start = datetime.datetime.now
    # to pass args use a tuple
    # NOTE: if only one argiment have comma after the value eg args=("Pablo Honey",)
    chore1 = threading.Thread(target=walk_dog_args, args=("Pablo Honey",))
    chore2 = threading.Thread(target=take_out_trash)
    chore3 = threading.Thread(target=get_mail)

    chore1.start()
    chore2.start()
    chore3.start()
    chore1.join()
    chore2.join()
    chore3.join()

    end = datetime.datetime.now()
    timetaken = end - start
    print(timetaken)


if __name__ == "__main__":
    main_threading_arguments()