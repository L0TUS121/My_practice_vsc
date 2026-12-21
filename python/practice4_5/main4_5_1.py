import random
import threading
import time


class HeartbeatChecker:
    def __init__(self, servers):
        self.servers = servers
        self.stop_event = threading.Event()
        self.lock = threading.Lock()
        self.statuses = {}
        self.current_timer = None
        self.cycle_count = 0

    def check_server(self, server_name):
        delay = random.uniform(0.1, 4.0)
        time.sleep(delay)
        status = "DOWN" if random.random() < 0.15 else "UP"
        with self.lock:
            if self.statuses.get(server_name) != "TIMEOUT":
                self.statuses[server_name] = status

    def poll_cycle(self):
        """Один цикл опитування всіх серверів."""
        if self.stop_event.is_set():
            return
        self.cycle_count += 1
        print(
            f"\n[Цикл {self.cycle_count}] Старт опитування {len(self.servers)} серверів..."
        )
        with self.lock:
            self.statuses.clear()
        threads = {}
        for server in self.servers:
            t = threading.Thread(
                target=self.check_server, args=(server,), daemon=True
            )
            threads[server] = t
            t.start()
        deadline = time.time() + 3.0
        for server, thread in threads.items():
            remaining_time = max(0.0, deadline - time.time())
            thread.join(timeout=remaining_time)
            if thread.is_alive():
                with self.lock:
                    self.statuses[server] = "TIMEOUT"
        print("\n")
        with self.lock:
            for server in self.servers:
                st = self.statuses.get(server, "UNKNOWN")

                if st == "UP":
                    marker = "[  OK  ] - UP"
                elif st == "DOWN":
                    marker = "[ FAIL ] - DOWN"
                else:
                    marker = "[ TIME ] - TIMEOUT (>3s)"

                print(f"{server:10} - {marker}")
            up_cnt = sum(1 for s in self.statuses.values() if s == "UP")
            down_cnt = sum(1 for s in self.statuses.values() if s == "DOWN")
            timeout_cnt = sum(
                1 for s in self.statuses.values() if s == "TIMEOUT"
            )
        print(f"\nПідсумок: UP: {up_cnt}  DOWN: {down_cnt}  TIMEOUT: {timeout_cnt}")
        if not self.stop_event.is_set():
            print("Наступний цикл через 10 секунд... (Ctrl+C для виходу)")
            self.current_timer = threading.Timer(10.0, self.poll_cycle)
            self.current_timer.start()

    def start(self):
        """Запуск моніторингу."""
        print("Heartbeat запущена")
        self.current_timer = threading.Timer(0, self.poll_cycle)
        self.current_timer.start()
        try:
            while not self.stop_event.is_set():
                time.sleep(0.5)
        except KeyboardInterrupt:
            print("\nЗупинка")
            self.stop()

    def stop(self):
        """Коректна зупинка."""
        self.stop_event.set()
        if self.current_timer is not None:
            self.current_timer.cancel()
        print("Система Heartbeat повністю зупинена")


if __name__ == "__main__":
    servers = [f"server_{i:02d}" for i in range(1, 21)]
    checker = HeartbeatChecker(servers)
    checker.start()