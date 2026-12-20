import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Consumer;

public class App {
    public static void main(String[] args) {
        MailService<String> mailService = new MailService<>();
        mailService.accept(new MailMessage("alice@example.com", "bob@example.com", "Hello"));
        mailService.accept(new MailMessage("alice@example.com", "bob@example.com", "World"));

        System.out.println(mailService.getMailBox().get("bob@example.com"));
    }

    // MailMessage и Salary имеют практически идентичный интерфейс
    // за исключением типа поля content. Давайте абстрагируем это знание в интерфейс.
    public static interface Sendable<T> {
        String getFrom();
        String getTo();
        T getContent();
    }

    // Абстрагируем логику хранения всех элементов класса во внутренних полях класса,
    // создав класс SimpleSendable. Не забудем указать реализуемый интерфейс.
    public static class SimpleSendable<T> implements Sendable<T> {
        private final String from;
        private final String to;
        private final T content;

        public SimpleSendable(String from, String to, T content) {
            this.from = from;
            this.to = to;
            this.content = content;
        }

        @Override
        public String getFrom() {
            return from;
        }

        @Override
        public String getTo() {
            return to;
        }

        @Override
        public T getContent() {
            return content;
        }
    }

    // Теперь объявим MailMessage и Salary, отнаследовавшись от SimpleSendable
    // с конкретным параметром типа.
    public static class MailMessage extends SimpleSendable<String> {
        public MailMessage(String from, String to, String content) {
            super(from, to, content);
        }
    }

    public static class Salary extends SimpleSendable<Integer> {
        public Salary(String from, String to, Integer content) {
            super(from, to, content);
        }
    }

    // forEachOrdered и forEach ожидают в качестве аргумента класс,
    // реализующий интерфейс Consumer.
    // Судя по исходному коду, Consumer потребляет письма с содержимым,
    // соответствующим параметру класса MailService.
    public static class MailService<T> implements Consumer<Sendable<T>> {

        // Если внимательно посмотреть на исходный код задания, можно заметить,
        // что логика метода get у получаемого в getMailBox Map'а при отсутствующем элементе
        // отличается от логики стандартных коллекций. Переназначим эту логику в анонимном
        // наследнике HashMap.
        private final Map<String, List<T>> messagesMap = new HashMap<String, List<T>>() {
            @Override
            public List<T> get(Object key) {
                if (this.containsKey(key)) {
                    return super.get(key);
                } else {
                    return Collections.emptyList();
                }
            }
        };

        @Override
        public void accept(Sendable<T> sendable) {
            List<T> ts = messagesMap.get(sendable.getTo());
            if (ts.isEmpty()) {
                ts = new ArrayList<>();
            }
            ts.add(sendable.getContent());
            messagesMap.put(sendable.getTo(), ts);
        }

        public Map<String, List<T>> getMailBox() {
            return messagesMap;
        }
    }
}