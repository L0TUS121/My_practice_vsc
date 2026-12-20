import socket
import threading
import time


class HeartbeatMonitor:
    def __init__(self, servers, interval=10, timeout=2):
        self.servers = servers
        self.interval = interval
        self.timeout = timeout
        self.stop_event = threading.Event()
        self.print_lock = threading.Lock()
        self.timer_lock = threading.Lock()
        self.timer = None

    def check_server(self, server):
        if self.stop_event.is_set():
            return
        host, port = server
        try:
            with socket.create_connection(
                (host, port),
                timeout=self.timeout
            ):
                status = "ДОСТУПНИЙ"
        except socket.timeout:
            status = f"ТАЙМАУТ ({self.timeout} с)"
        except OSError as error:
            status = f"НЕДОСТУПНИЙ: {error}"
        with self.print_lock:
            current_time = time.strftime("%H:%M:%S")
            print(f"[{current_time}] {host}:{port} — {status}")

    def run_check(self):
        if self.stop_event.is_set():
            return
        started_at = time.monotonic()
        with self.print_lock:
            print("\n--- Початок перевірки серверів ---")
        threads = []
        for server in self.servers:
            if self.stop_event.is_set():
                break
            thread = threading.Thread(
                target=self.check_server,
                args=(server,)
            )
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        if self.stop_event.is_set():
            return

        elapsed = time.monotonic() - started_at
        delay = max(0, self.interval - elapsed)

        self.schedule_check(delay)

    def schedule_check(self, delay):
        with self.timer_lock:
            if self.stop_event.is_set():
                return

            self.timer = threading.Timer(delay, self.run_check)
            self.timer.start()

    def start(self):
        self.schedule_check(0)

    def stop(self):
        with self.timer_lock:
            self.stop_event.set()
            timer = self.timer

            if timer is not None:
                timer.cancel()

        if timer is not None:
            timer.join()


def main():
    servers = [(f"192.0.2.{i}", 443) for i in range(1, 21)]

    monitor = HeartbeatMonitor(
        servers=servers,
        interval=10,
        timeout=2
    )

    print("Моніторинг запущено. Для зупинки натисніть Ctrl+C.")
    monitor.start()

    try:
        monitor.stop_event.wait()
    except KeyboardInterrupt:
        print("\nОтримано команду зупинки...")
    finally:
        monitor.stop()
        print("Моніторинг зупинено.")


if __name__ == "__main__":
    main()