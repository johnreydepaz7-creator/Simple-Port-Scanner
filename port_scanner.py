import threading
import socket

ask_ip = input("Please enter your IP Address: ")
ask_portBeg = int(input("Please enter your start port: "))
ask_portEnd = int(input("Please enter your end port: "))


def scan_port(ask_ip, ask_portBeg, ask_portEnd):
    for port in range(ask_portBeg, ask_portEnd + 1):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.3)
            code = s.connect_ex((ask_ip, port))
            if code == 0:
                print("Port %d is open" % (port))
        except socket.error as err:
            print("Socket creation failed with error %s" % (err))

        finally:
            s.close()


total_ports = ask_portEnd - ask_portBeg + 1

total_threads = 105
port_per_thread = total_ports // total_threads

threads = []
for i in range(total_threads):
    start_port = ask_portBeg + i * port_per_thread
    end_port = start_port + port_per_thread - 1
    if i == total_threads - 1:
        end_port = ask_portEnd

    thread = threading.Thread(target=scan_port, args=(ask_ip, start_port, end_port))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Port scanning completed.")